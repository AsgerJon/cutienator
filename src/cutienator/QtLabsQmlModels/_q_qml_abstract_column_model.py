"""
QQmlAbstractColumnModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsQmlModels/6.12.0/QtLabsQmlModels/private/qqmlabstractcolumnmodel_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQmlAbstractColumnModel to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQmlTableModelColumn
  from ..QtCore import QByteArray, QLatin1String, QMetaObject, QModelIndex
  from ..QtCore import QObject, QVariant
  from ..QtQml import QJSValue
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJSValue = WAIT['QJSValue']
  QLatin1String = WAIT['QLatin1String']
  QModelIndex = WAIT['QModelIndex']
  QObject = WAIT['QObject']
  QQmlTableModelColumn = WAIT['QQmlTableModelColumn']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlAbstractColumnModel(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlAbstractColumnModel: a plain Python object
  standing in front of one C++ QQmlAbstractColumnModel.

  What exists
  -----------

  Every function of Qt's QQmlAbstractColumnModel that has a ritual and that
  Python can call so far, 25 names in all: 'metaObject', 'tr',
  'columns_append', 'columns_count', 'columns_at', 'columns_clear',
  'columns_replace', 'columns_removeLast', 'data', 'setData', 'roleNames',
  'flags', 'columnCountChanged', 'rowsChanged', 'classBegin',
  'componentComplete', 'firstRow', 'setInitialRows', 'dataPrivate',
  'setDataPrivate', 'fetchColumnRoleData', 'fetchColumnMetadata',
  'validateRowType', 'validateNewRow', 'jsTypeName'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlAbstractColumnModel that Python can read are attributes, 5 in all:
  'mColumns', 'mComponentCompleted', 'mColumnCount', 'mColumnMetadata',
  'mRoleNames'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlAbstractColumnModel::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQmlAbstractColumnModel::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQmlAbstractColumnModel::qt_qmlMarker_anonymous()': one of
    Qt's own inner workings.
  - Qt's 'QQmlAbstractColumnModel::~QQmlAbstractColumnModel()': the
    destructor: Python never removes a C++ QQmlAbstractColumnModel.
  - Qt's 'QQmlListProperty<QQmlTableModelColumn>
    QQmlAbstractColumnModel::columns()': gives a type Python has no way to
    take yet.
  - Qt's 'std::optional<QVariantList>
    QQmlAbstractColumnModel::validateRowsArgument(const QVariant &rows)
    const': gives a type Python has no way to take yet.

  What has no ritual
  ------------------

  6 of the 40 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QQmlAbstractColumnModel is created at the first use, not by
    'QQmlAbstractColumnModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlAbstractColumnModel.
  - Qt tells when it has removed the C++ QQmlAbstractColumnModel. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQmlAbstractColumnModel that has no cute function yet,
    'columns', 'validateRowsArgument', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlAbstractColumnModel, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class ColumnRole(CuteNum, scoped=True):
    """
    The enum 'QQmlAbstractColumnModel::ColumnRole' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    StringRole = Kee[int](0)
    FunctionRole = Kee[int](1)

  class NewRowOperationFlag(CuteNum):
    """
    The enum 'QQmlAbstractColumnModel::NewRowOperationFlag' of Qt, with the 3
    names Qt gives in it.
    """

    OtherOperation = Kee[int](0)
    SetRowsOperation = Kee[int](1)
    AppendOperation = Kee[int](2)

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQmlAbstractColumnModel::QmlIsAnonymous' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    yes = Kee[int](1)

  #  The classes Qt writes inside QQmlAbstractColumnModel, each a class in
  #  here as in C++.

  class ColumnMetadata(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlAbstractColumnModel::ColumnMetadata: a plain
    Python object standing in front of one C++
    QQmlAbstractColumnModel::ColumnMetadata.

    C++ hands a QQmlAbstractColumnModel::ColumnMetadata around as a copy, so
    every C++ QQmlAbstractColumnModel::ColumnMetadata behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlAbstractColumnModel::ColumnMetadata yet. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlAbstractColumnModel::ColumnMetadata::~ColumnMetadata()': the
      destructor: Python removes its C++
      QQmlAbstractColumnModel::ColumnMetadata by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQmlAbstractColumnModel::ColumnMetadata is created at the first
      use, not by 'QQmlAbstractColumnModel::ColumnMetadata(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlAbstractColumnModel::ColumnMetadata back gives
      a copy the ritual made for Python, in a new cute
      QQmlAbstractColumnModel::ColumnMetadata.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlAbstractColumnModel::ColumnMetadata'

    #  Qt's '~QQmlAbstractColumnModel::ColumnMetadata()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlAbstractColumnModel::ColumnMetadata behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QQmlAbstractColumnModel14ColumnMetadataD1Ev')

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

    def __copy__(self) -> ColumnMetadata:
      """
      Gives a new QQmlAbstractColumnModel::ColumnMetadata made by Qt's copy
      constructor: a C++ QQmlAbstractColumnModel::ColumnMetadata of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlAbstractColumnModel.ColumnMetadata(self)

    def __deepcopy__(self, memo: dict) -> ColumnMetadata:
      """As '__copy__': C++ copies a QQmlAbstractColumnModel::ColumnMetadata whole."""
      return QQmlAbstractColumnModel.ColumnMetadata(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlAbstractColumnModel::ColumnMetadata::ColumnMetadata()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlabstractcolumnmodel-columnmetadata.html
      """
      #  QQmlAbstractColumnModel::ColumnMetadata::ColumnMetadata()
      self._noteCreation(
          QQmlAbstractColumnModel.ColumnMetadata, lambda: Rituals.callFrom(
              'QtLabsQmlModels',
              'ritual_ZN23QQmlAbstractColumnModel14ColumnMetadataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlAbstractColumnModel.ColumnMetadata,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlAbstractColumnModel::ColumnMetadata::ColumnMetadata(const
      QQmlAbstractColumnModel::ColumnMetadata &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlabstractcolumnmodel-columnmetadata.html

      Parameters
      ----------

      other : QQmlAbstractColumnModel.ColumnMetadata
        Passed on as a value: Qt reads the C++
        QQmlAbstractColumnModel::ColumnMetadata, which stays Python's own.
      """
      #  QQmlAbstractColumnModel::ColumnMetadata::ColumnMetadata(const
      #      QQmlAbstractColumnModel::ColumnMetadata &other)
      self._noteCreation(
          QQmlAbstractColumnModel.ColumnMetadata, lambda: Rituals.callFrom(
              'QtLabsQmlModels',
              'ritual_ZN23QQmlAbstractColumnModel14ColumnMetadataC1ERKS0_',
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

  #  Qt's 'QList<QQmlAbstractColumnModel::ColumnMetadata>': the list of
  #  QQmlAbstractColumnModel::ColumnMetadata, which 'QList[ColumnMetadata]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QQmlAbstractColumnModel::ColumnMetadata.
  QList.createSpecialization(
      ColumnMetadata, 'value',
      make='ritual_list_make_QQmlAbstractColumnModel__ColumnMetadata',
      add='ritual_list_add_QQmlAbstractColumnModel__ColumnMetadata',
      size='ritual_list_size_QQmlAbstractColumnModel__ColumnMetadata',
      at='ritual_list_at_QQmlAbstractColumnModel__ColumnMetadata',
      drop='ritual_list_drop_QQmlAbstractColumnModel__ColumnMetadata',
  )

  class ColumnRoleMetadata(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlAbstractColumnModel::ColumnRoleMetadata: a
    plain Python object standing in front of one C++
    QQmlAbstractColumnModel::ColumnRoleMetadata.

    C++ hands a QQmlAbstractColumnModel::ColumnRoleMetadata around as a copy,
    so every C++ QQmlAbstractColumnModel::ColumnRoleMetadata behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQmlAbstractColumnModel::ColumnRoleMetadata that
    has a ritual and that Python can call so far, 1 name in all: 'isValid'.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QQmlAbstractColumnModel::ColumnRoleMetadata that Python can read
    are attributes, 3 in all: 'name', 'type', 'typeName'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlAbstractColumnModel::ColumnRoleMetadata::ColumnRoleMetadata(
      ColumnRole role, QString name, int type, QString typeName)': names the
      enum 'QQmlAbstractColumnModel::ColumnRole', whose class cannot be named
      here.
    - Qt's
      'QQmlAbstractColumnModel::ColumnRoleMetadata::~ColumnRoleMetadata()':
      the destructor: Python removes its C++
      QQmlAbstractColumnModel::ColumnRoleMetadata by it, and has no other use
      for it.
    - Qt's 'reads the data member ColumnRole
      QQmlAbstractColumnModel::ColumnRoleMetadata::columnRole': gives the
      enum 'QQmlAbstractColumnModel::ColumnRole', whose class cannot be named
      here.

    What to expect
    --------------

    - The C++ QQmlAbstractColumnModel::ColumnRoleMetadata is created at the
      first use, not by 'QQmlAbstractColumnModel::ColumnRoleMetadata(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlAbstractColumnModel::ColumnRoleMetadata back
      gives a copy the ritual made for Python, in a new cute
      QQmlAbstractColumnModel::ColumnRoleMetadata.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlAbstractColumnModel::ColumnRoleMetadata'

    #  Qt's '~QQmlAbstractColumnModel::ColumnRoleMetadata()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlAbstractColumnModel::ColumnRoleMetadata behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QQmlAbstractColumnModel18ColumnRoleMetadataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlAbstractColumnModel::ColumnRoleMetadata,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    name = Field()
    type = Field()
    typeName = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlAbstractColumnModel::ColumnRoleMetadata::name'.
      """
      #  reads the data member QString
      #      QQmlAbstractColumnModel::ColumnRoleMetadata::name
      return self.uglySide.call(
          'ritual_get_23QQmlAbstractColumnModel18ColumnRoleMetadata4name',
      )

    @type.GET
    def _getType(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlAbstractColumnModel::ColumnRoleMetadata::type'.
      """
      #  reads the data member int
      #      QQmlAbstractColumnModel::ColumnRoleMetadata::type
      return self.uglySide.call(
          'ritual_get_23QQmlAbstractColumnModel18ColumnRoleMetadata4type',
      )

    @typeName.GET
    def _getTypeName(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlAbstractColumnModel::ColumnRoleMetadata::typeName'.
      """
      #  reads the data member QString
      #      QQmlAbstractColumnModel::ColumnRoleMetadata::typeName
      return self.uglySide.call(
          'ritual_get_23QQmlAbstractColumnModel18ColumnRoleMetadata8typeNam'
          'e',
      )

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QQmlAbstractColumnModel::ColumnRoleMetadata::isValid()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlabstractcolumnmodel-columnrolemetadata.html
      """
      #  bool QQmlAbstractColumnModel::ColumnRoleMetadata::isValid() const
      return self.uglySide.call(
          'ritual_ZNK23QQmlAbstractColumnModel18ColumnRoleMetadata7isValidE'
          'v',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlAbstractColumnModel::ColumnRoleMetadata::name'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      QQmlAbstractColumnModel::ColumnRoleMetadata::name
      self.uglySide.call(
          'ritual_set_23QQmlAbstractColumnModel18ColumnRoleMetadata4name',
          value,
      )

    @type.SET
    def _setType(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlAbstractColumnModel::ColumnRoleMetadata::type'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('type', value, int)
      #  writes the data member int
      #      QQmlAbstractColumnModel::ColumnRoleMetadata::type
      self.uglySide.call(
          'ritual_set_23QQmlAbstractColumnModel18ColumnRoleMetadata4type',
          value,
      )

    @typeName.SET
    def _setTypeName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlAbstractColumnModel::ColumnRoleMetadata::typeName'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('typeName', value, str)
      #  writes the data member QString
      #      QQmlAbstractColumnModel::ColumnRoleMetadata::typeName
      self.uglySide.call(
          'ritual_set_23QQmlAbstractColumnModel18ColumnRoleMetadata8typeNam'
          'e',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ColumnRoleMetadata:
      """
      Gives a new QQmlAbstractColumnModel::ColumnRoleMetadata made by Qt's
      copy constructor: a C++ QQmlAbstractColumnModel::ColumnRoleMetadata of
      its own, which Python owns, holding what this one holds.
      """
      return QQmlAbstractColumnModel.ColumnRoleMetadata(self)

    def __deepcopy__(self, memo: dict) -> ColumnRoleMetadata:
      """As '__copy__': C++ copies a QQmlAbstractColumnModel::ColumnRoleMetadata whole."""
      return QQmlAbstractColumnModel.ColumnRoleMetadata(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlAbstractColumnModel::ColumnRoleMetadata::ColumnRoleMetadata()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlabstractcolumnmodel-columnrolemetadata.html
      """
      #  QQmlAbstractColumnModel::ColumnRoleMetadata::ColumnRoleMetadata()
      self._noteCreation(
          QQmlAbstractColumnModel.ColumnRoleMetadata,
          lambda: Rituals.callFrom(
              'QtLabsQmlModels',
              'ritual_ZN23QQmlAbstractColumnModel18ColumnRoleMetadataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlAbstractColumnModel.ColumnRoleMetadata,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlAbstractColumnModel::ColumnRoleMetadata::ColumnRoleMetadata(const
      QQmlAbstractColumnModel::ColumnRoleMetadata &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlabstractcolumnmodel-columnrolemetadata.html

      Parameters
      ----------

      other : QQmlAbstractColumnModel.ColumnRoleMetadata
        Passed on as a value: Qt reads the C++
        QQmlAbstractColumnModel::ColumnRoleMetadata, which stays Python's
        own.
      """
      #  QQmlAbstractColumnModel::ColumnRoleMetadata::ColumnRoleMetadata(
      #      const QQmlAbstractColumnModel::ColumnRoleMetadata &other)
      self._noteCreation(
          QQmlAbstractColumnModel.ColumnRoleMetadata,
          lambda: Rituals.callFrom(
              'QtLabsQmlModels',
              'ritual_ZN23QQmlAbstractColumnModel18ColumnRoleMetadataC1ERKS'
              '0_',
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
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQmlAbstractColumnModel::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlAbstractColumnModel::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtLabsQmlModels', 'ritual_ZN23QQmlAbstractColumnModel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QQmlTableModelColumn)
  @overload(int, NoneType)
  @overload(NoneType, QQmlTableModelColumn)
  @overload(NoneType, NoneType)
  def columns_append(
      property: Optional[int],
      value: Optional[QQmlTableModelColumn],
  ) -> None:
    """
    Calls Qt's 'void QQmlAbstractColumnModel::columns_append(
    QQmlListProperty<QQmlTableModelColumn> *property, QQmlTableModelColumn
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#columns_append

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQmlTableModelColumn>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    value : Optional[QQmlTableModelColumn]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlAbstractColumnModel::columns_append(
    #      QQmlListProperty<QQmlTableModelColumn> *property,
    #      QQmlTableModelColumn *value)
    Rituals.callFrom(
        'QtLabsQmlModels',
        'ritual_ZN23QQmlAbstractColumnModel14columns_appendEP16QQmlListProp'
        'ertyI20QQmlTableModelColumnEPS1_',
        property, CuteMixin._addressOf(value),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def columns_count(property: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQmlAbstractColumnModel::columns_count(
    QQmlListProperty<QQmlTableModelColumn> *property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#columns_count

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQmlTableModelColumn>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQmlAbstractColumnModel::columns_count(
    #      QQmlListProperty<QQmlTableModelColumn> *property)
    return Rituals.callFrom(
        'QtLabsQmlModels',
        'ritual_ZN23QQmlAbstractColumnModel13columns_countEP16QQmlListPrope'
        'rtyI20QQmlTableModelColumnE',
        property,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def columns_at(
      property: Optional[int],
      index: int,
  ) -> Optional[QQmlTableModelColumn]:
    """
    Calls Qt's 'QQmlTableModelColumn *QQmlAbstractColumnModel::columns_at(
    QQmlListProperty<QQmlTableModelColumn> *property, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#columns_at

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQmlTableModelColumn>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQmlTableModelColumn]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlTableModelColumn *QQmlAbstractColumnModel::columns_at(
    #      QQmlListProperty<QQmlTableModelColumn> *property, qsizetype index)
    address = Rituals.callFrom(
        'QtLabsQmlModels',
        'ritual_ZN23QQmlAbstractColumnModel10columns_atEP16QQmlListProperty'
        'I20QQmlTableModelColumnEx',
        property, index,
    )
    from . import QQmlTableModelColumn
    return QQmlTableModelColumn._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def columns_clear(property: Optional[int]) -> None:
    """
    Calls Qt's 'void QQmlAbstractColumnModel::columns_clear(
    QQmlListProperty<QQmlTableModelColumn> *property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#columns_clear

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQmlTableModelColumn>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQmlAbstractColumnModel::columns_clear(
    #      QQmlListProperty<QQmlTableModelColumn> *property)
    Rituals.callFrom(
        'QtLabsQmlModels',
        'ritual_ZN23QQmlAbstractColumnModel13columns_clearEP16QQmlListPrope'
        'rtyI20QQmlTableModelColumnE',
        property,
    )

  @staticmethod
  @overload(int, int, QQmlTableModelColumn)
  @overload(int, int, NoneType)
  @overload(NoneType, int, QQmlTableModelColumn)
  @overload(NoneType, int, NoneType)
  def columns_replace(
      property: Optional[int],
      index: int,
      value: Optional[QQmlTableModelColumn],
  ) -> None:
    """
    Calls Qt's 'void QQmlAbstractColumnModel::columns_replace(
    QQmlListProperty<QQmlTableModelColumn> *property, qsizetype index,
    QQmlTableModelColumn *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#columns_replace

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQmlTableModelColumn>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    value : Optional[QQmlTableModelColumn]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlAbstractColumnModel::columns_replace(
    #      QQmlListProperty<QQmlTableModelColumn> *property, qsizetype index,
    #      QQmlTableModelColumn *value)
    Rituals.callFrom(
        'QtLabsQmlModels',
        'ritual_ZN23QQmlAbstractColumnModel15columns_replaceEP16QQmlListPro'
        'pertyI20QQmlTableModelColumnExPS1_',
        property, index, CuteMixin._addressOf(value),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def columns_removeLast(property: Optional[int]) -> None:
    """
    Calls Qt's 'void QQmlAbstractColumnModel::columns_removeLast(
    QQmlListProperty<QQmlTableModelColumn> *property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#columns_removeLast

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQmlTableModelColumn>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQmlAbstractColumnModel::columns_removeLast(
    #      QQmlListProperty<QQmlTableModelColumn> *property)
    Rituals.callFrom(
        'QtLabsQmlModels',
        'ritual_ZN23QQmlAbstractColumnModel18columns_removeLastEP16QQmlList'
        'PropertyI20QQmlTableModelColumnE',
        property,
    )

  @staticmethod
  @overload(QJSValue)
  def jsTypeName(v: QJSValue) -> QLatin1String:
    """
    Calls Qt's 'QLatin1StringView QQmlAbstractColumnModel::jsTypeName(const
    QJSValue &v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#jsTypeName

    Parameters
    ----------

    v : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.
    """
    #  QLatin1StringView QQmlAbstractColumnModel::jsTypeName(const QJSValue
    #      &v)
    address = Rituals.callFrom(
        'QtLabsQmlModels',
        'ritual_ZN23QQmlAbstractColumnModel10jsTypeNameERK8QJSValue',
        CuteMixin._valueOf(v),
    )
    from ..QtCore import QLatin1String
    return QLatin1String._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlAbstractColumnModel'
  #  The signals Qt declares in QQmlAbstractColumnModel, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('columnCountChanged', 'rowsChanged')

  #  A C++ QQmlAbstractColumnModel Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlAbstractColumnModel'

  #  The functions Qt calls itself that QQmlAbstractColumnModel is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'firstRow': (
          ('_ZNK23QQmlAbstractColumnModel8firstRowEv',
           ('address', 'value', 'QtCore:QVariant'),
           ()),
      ),
      'setInitialRows': (
          ('_ZN23QQmlAbstractColumnModel14setInitialRowsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'dataPrivate': (
          ('_ZNK23QQmlAbstractColumnModel11dataPrivateERK11QModelIndexRK7QS'
           'tring',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('address', 'text', ''),
           )),
      ),
      'setDataPrivate': (
          ('_ZN23QQmlAbstractColumnModel14setDataPrivateERK11QModelIndexRK7'
           'QString8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QModelIndex'),
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'validateNewRow': (
          ('_ZNK23QQmlAbstractColumnModel14validateNewRowE13QLatin1StringRK'
           '8QVariantNS_19NewRowOperationFlagE',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QLatin1String'),
               ('address', 'value', 'QtCore:QVariant'),
               ('int', 'enum',
                'QtLabsQmlModels:QQmlAbstractColumnModel.NewRowOperationFlag'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlAbstractColumnModel, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  mColumns = Field()
  mComponentCompleted = Field()
  mColumnCount = Field()
  mColumnMetadata = Field()
  mRoleNames = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mColumns.GET
  def _getMColumns(self) -> QList[QQmlTableModelColumn]:
    """
    Reads Qt's data member 'QList<QQmlTableModelColumn *>
    QQmlAbstractColumnModel::mColumns' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlAbstractColumnModel. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlTableModelColumn *>
    #      QQmlAbstractColumnModel::mColumns
    address = self.uglySide.call(
        'ritual_get_23QQmlAbstractColumnModel8mColumns',
    )
    from . import QQmlTableModelColumn
    return QList[QQmlTableModelColumn]._cuteInside(address, self)

  @mComponentCompleted.GET
  def _getMComponentCompleted(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlAbstractColumnModel::mComponentCompleted'.
    """
    #  reads the data member bool
    #      QQmlAbstractColumnModel::mComponentCompleted
    return self.uglySide.call(
        'ritual_get_23QQmlAbstractColumnModel19mComponentCompleted',
    )

  @mColumnCount.GET
  def _getMColumnCount(self) -> int:
    """
    Reads Qt's data member 'int QQmlAbstractColumnModel::mColumnCount'.
    """
    #  reads the data member int QQmlAbstractColumnModel::mColumnCount
    return self.uglySide.call(
        'ritual_get_23QQmlAbstractColumnModel12mColumnCount',
    )

  @mColumnMetadata.GET
  def _getMColumnMetadata(self) -> QList[ColumnMetadata]:
    """
    Reads Qt's data member 'QList<QQmlAbstractColumnModel::ColumnMetadata>
    QQmlAbstractColumnModel::mColumnMetadata' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlAbstractColumnModel. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ColumnMetadata>
    #      QQmlAbstractColumnModel::mColumnMetadata
    address = self.uglySide.call(
        'ritual_get_23QQmlAbstractColumnModel15mColumnMetadata',
    )
    return QList[QQmlAbstractColumnModel.ColumnMetadata]._cuteInside(address, self)

  @mRoleNames.GET
  def _getMRoleNames(self) -> QHash[int, QByteArray]:
    """
    Reads Qt's data member 'QHash<int, QByteArray>
    QQmlAbstractColumnModel::mRoleNames' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlAbstractColumnModel. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<int, QByteArray>
    #      QQmlAbstractColumnModel::mRoleNames
    address = self.uglySide.call(
        'ritual_get_23QQmlAbstractColumnModel10mRoleNames',
    )
    from ..QtCore import QByteArray
    return QHash[int, QByteArray]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlAbstractColumnModel::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlAbstractColumnModel::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QQmlAbstractColumnModel10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QModelIndex, str)
  def data(self, index: QModelIndex, role: str) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlAbstractColumnModel::data(const QModelIndex
    &index, const QString &role) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#data

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    role : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlAbstractColumnModel::data(const QModelIndex &index, const
    #      QString &role) const
    address = self.uglySide.call(
        'ritual_ZNK23QQmlAbstractColumnModel4dataERK11QModelIndexRK7QString',
        self._valueOf(index), role,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QModelIndex)
  @overload(QModelIndex, int)
  def data(self, index: QModelIndex, role: int = 0) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlAbstractColumnModel::data(const QModelIndex
    &index, int role) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#data

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    role : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlAbstractColumnModel::data(const QModelIndex &index, int
    #      role) const
    ritual = 'ritual_ZNK23QQmlAbstractColumnModel4dataERK11QModelIndexi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QQmlAbstractColumnModel4dataERK11QModelIndexi')
    address = self.uglySide.call(ritual, self._valueOf(index), role)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def roleNames(self) -> QHash[int, QByteArray]:
    """
    Calls Qt's 'QHash<int, QByteArray> QQmlAbstractColumnModel::roleNames()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#roleNames

    Returns
    -------

    QHash[int, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<int, QByteArray> QQmlAbstractColumnModel::roleNames() const
    ritual = 'ritual_ZNK23QQmlAbstractColumnModel9roleNamesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QQmlAbstractColumnModel9roleNamesEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QHash[int, QByteArray]._cuteOwning(address)

  @overload(QModelIndex)
  def flags(self, index: QModelIndex) -> Qt.ItemFlags:
    """
    Calls Qt's 'Qt::ItemFlags QQmlAbstractColumnModel::flags(const
    QModelIndex &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#flags

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Qt.ItemFlags
      The value standing for the combination Qt gave back.
    """
    #  Qt::ItemFlags QQmlAbstractColumnModel::flags(const QModelIndex &index)
    #      const
    ritual = 'ritual_ZNK23QQmlAbstractColumnModel5flagsERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QQmlAbstractColumnModel5flagsERK11QModelIndex')
    return Qt.ItemFlags(self.uglySide.call(ritual, self._valueOf(index)))

  @abstract
  def firstRow(self) -> QVariant:
    """
    Qt's 'QVariant QQmlAbstractColumnModel::firstRow() const', an abstract
    method: a class built on QQmlAbstractColumnModel writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#firstRow

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """

  @overload(QModelIndex, str)
  @abstract
  def dataPrivate(self, index: QModelIndex, roleName: str) -> QVariant:
    """
    Qt's 'QVariant QQmlAbstractColumnModel::dataPrivate(const QModelIndex
    &index, const QString &roleName) const', an abstract method: a class
    built on QQmlAbstractColumnModel writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#dataPrivate

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roleName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """

  @overload(str, QQmlTableModelColumn, int)
  @overload(str, NoneType, int)
  def fetchColumnRoleData(
      self,
      roleNameKey: str,
      tableModelColumn: Optional[QQmlTableModelColumn],
      columnIndex: int,
  ) -> ColumnRoleMetadata:
    """
    Calls Qt's 'ColumnRoleMetadata
    QQmlAbstractColumnModel::fetchColumnRoleData(const QString &roleNameKey,
    QQmlTableModelColumn *tableModelColumn, int columnIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#fetchColumnRoleData

    Parameters
    ----------

    roleNameKey : str
      Passed on as it is: a QString is made of it for the call.

    tableModelColumn : Optional[QQmlTableModelColumn]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    columnIndex : int
      Passed on as it is.

    Returns
    -------

    ColumnRoleMetadata
      A new cute QQmlAbstractColumnModel::ColumnRoleMetadata around the copy
      Qt gave back. Python owns it.
    """
    #  ColumnRoleMetadata QQmlAbstractColumnModel::fetchColumnRoleData(const
    #      QString &roleNameKey, QQmlTableModelColumn *tableModelColumn, int
    #      columnIndex) const
    address = self.uglySide.call(
        'ritual_ZNK23QQmlAbstractColumnModel19fetchColumnRoleDataERK7QStrin'
        'gP20QQmlTableModelColumni',
        roleNameKey, self._addressOf(tableModelColumn), columnIndex,
    )
    return QQmlAbstractColumnModel.ColumnRoleMetadata._cuteOwning(address)

  @overload(QLatin1String, QVariant)
  def validateRowType(
      self,
      functionName: QLatin1String,
      row: QVariant,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlAbstractColumnModel::validateRowType(QLatin1StringView functionName,
    const QVariant &row) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#validateRowType

    Parameters
    ----------

    functionName : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    row : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QQmlAbstractColumnModel::validateRowType(QLatin1StringView
    #      functionName, const QVariant &row) const
    return self.uglySide.call(
        'ritual_ZNK23QQmlAbstractColumnModel15validateRowTypeE13QLatin1Stri'
        'ngRK8QVariant',
        self._valueOf(functionName), self._valueOf(row),
    )

  @overload(QLatin1String, QVariant)
  @overload(QLatin1String, QVariant, NewRowOperationFlag)
  def validateNewRow(
      self,
      functionName: QLatin1String,
      row: QVariant,
      operation: NewRowOperationFlag = NewRowOperationFlag.OtherOperation,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlAbstractColumnModel::validateNewRow(QLatin1StringView functionName,
    const QVariant &row, NewRowOperationFlag operation) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#validateNewRow

    Parameters
    ----------

    functionName : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    row : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    operation : NewRowOperationFlag
      Passed on as its number. May be left out, as in Qt: it is then
      NewRowOperationFlag.OtherOperation.
    """
    #  bool QQmlAbstractColumnModel::validateNewRow(QLatin1StringView
    #      functionName, const QVariant &row, NewRowOperationFlag operation)
    #      const
    ritual = (
        'ritual_ZNK23QQmlAbstractColumnModel14validateNewRowE13QLatin1Strin'
        'gRK8QVariantNS_19NewRowOperationFlagE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QQmlAbstractColumnModel14validateNewRowE13QLatin'
          '1StringRK8QVariantNS_19NewRowOperationFlagE')
    return self.uglySide.call(
        ritual,
        self._valueOf(functionName), self._valueOf(row), operation.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mColumns.SET
  def _setMColumns(self, value: QList[QQmlTableModelColumn]) -> None:
    """
    Writes Qt's data member 'QList<QQmlTableModelColumn *>
    QQmlAbstractColumnModel::mColumns'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlTableModelColumn
    if isinstance(value, (list, tuple)):
      value = QList[QQmlTableModelColumn](value)
    if not isinstance(value, QList[QQmlTableModelColumn]):
      raise TypeException('mColumns', value, QList[QQmlTableModelColumn])
    #  writes the data member QList<QQmlTableModelColumn *>
    #      QQmlAbstractColumnModel::mColumns
    self.uglySide.call(
        'ritual_set_23QQmlAbstractColumnModel8mColumns',
        self._valueOf(value),
    )

  @mComponentCompleted.SET
  def _setMComponentCompleted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlAbstractColumnModel::mComponentCompleted'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mComponentCompleted', value, bool)
    #  writes the data member bool
    #      QQmlAbstractColumnModel::mComponentCompleted
    self.uglySide.call(
        'ritual_set_23QQmlAbstractColumnModel19mComponentCompleted', value,
    )

  @mColumnCount.SET
  def _setMColumnCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlAbstractColumnModel::mColumnCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mColumnCount', value, int)
    #  writes the data member int QQmlAbstractColumnModel::mColumnCount
    self.uglySide.call(
        'ritual_set_23QQmlAbstractColumnModel12mColumnCount', value,
    )

  @mColumnMetadata.SET
  def _setMColumnMetadata(self, value: QList[ColumnMetadata]) -> None:
    """
    Writes Qt's data member 'QList<QQmlAbstractColumnModel::ColumnMetadata>
    QQmlAbstractColumnModel::mColumnMetadata'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlAbstractColumnModel.ColumnMetadata](value)
    if not isinstance(value, QList[QQmlAbstractColumnModel.ColumnMetadata]):
      raise TypeException(
          'mColumnMetadata', value, QList[QQmlAbstractColumnModel.ColumnMetadata])
    #  writes the data member QList<ColumnMetadata>
    #      QQmlAbstractColumnModel::mColumnMetadata
    self.uglySide.call(
        'ritual_set_23QQmlAbstractColumnModel15mColumnMetadata',
        self._valueOf(value),
    )

  @mRoleNames.SET
  def _setMRoleNames(self, value: QHash[int, QByteArray]) -> None:
    """
    Writes Qt's data member 'QHash<int, QByteArray>
    QQmlAbstractColumnModel::mRoleNames'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QHash[int, QByteArray](value)
    if not isinstance(value, QHash[int, QByteArray]):
      raise TypeException('mRoleNames', value, QHash[int, QByteArray])
    #  writes the data member QHash<int, QByteArray>
    #      QQmlAbstractColumnModel::mRoleNames
    self.uglySide.call(
        'ritual_set_23QQmlAbstractColumnModel10mRoleNames',
        self._valueOf(value),
    )

  @overload(QModelIndex, QVariant, str)
  def setData(self, index: QModelIndex, value: QVariant, role: str) -> bool:
    """
    Calls Qt's 'bool QQmlAbstractColumnModel::setData(const QModelIndex
    &index, const QVariant &value, const QString &role)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#setData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    role : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlAbstractColumnModel::setData(const QModelIndex &index, const
    #      QVariant &value, const QString &role)
    return self.uglySide.call(
        'ritual_ZN23QQmlAbstractColumnModel7setDataERK11QModelIndexRK8QVari'
        'antRK7QString',
        self._valueOf(index), self._valueOf(value), role,
    )

  @overload(QModelIndex, QVariant)
  @overload(QModelIndex, QVariant, int)
  def setData(
      self,
      index: QModelIndex,
      value: QVariant,
      role: int = 0,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlAbstractColumnModel::setData(const QModelIndex
    &index, const QVariant &value, int role)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#setData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    role : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  bool QQmlAbstractColumnModel::setData(const QModelIndex &index, const
    #      QVariant &value, int role)
    ritual = (
        'ritual_ZN23QQmlAbstractColumnModel7setDataERK11QModelIndexRK8QVari'
        'anti')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QQmlAbstractColumnModel7setDataERK11QModelIndexRK'
          '8QVarianti')
    return self.uglySide.call(
        ritual, self._valueOf(index), self._valueOf(value), role,
    )

  @abstract
  def setInitialRows(self) -> None:
    """
    Qt's 'void QQmlAbstractColumnModel::setInitialRows()', an abstract
    method: a class built on QQmlAbstractColumnModel writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#setInitialRows
    """

  @overload(QModelIndex, str, QVariant)
  @abstract
  def setDataPrivate(
      self,
      index: QModelIndex,
      roleName: str,
      value: QVariant,
  ) -> None:
    """
    Qt's 'void QQmlAbstractColumnModel::setDataPrivate(const QModelIndex
    &index, const QString &roleName, QVariant value)', an abstract method: a
    class built on QQmlAbstractColumnModel writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#setDataPrivate

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roleName : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQmlAbstractColumnModel::QQmlAbstractColumnModel(QObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlAbstractColumnModel::QQmlAbstractColumnModel(QObject *parent)
    self._noteCreation(QQmlAbstractColumnModel, lambda: Rituals.callFrom(
        'QtLabsQmlModels', 'ritual_ZN23QQmlAbstractColumnModelC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def columnCountChanged(self) -> None:
    """
    Calls Qt's 'void QQmlAbstractColumnModel::columnCountChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#columnCountChanged
    """
    #  void QQmlAbstractColumnModel::columnCountChanged()
    self.uglySide.call(
        'ritual_ZN23QQmlAbstractColumnModel18columnCountChangedEv',
    )

  def rowsChanged(self) -> None:
    """
    Calls Qt's 'void QQmlAbstractColumnModel::rowsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#rowsChanged
    """
    #  void QQmlAbstractColumnModel::rowsChanged()
    self.uglySide.call('ritual_ZN23QQmlAbstractColumnModel11rowsChangedEv')

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQmlAbstractColumnModel::classBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#classBegin
    """
    #  void QQmlAbstractColumnModel::classBegin()
    ritual = 'ritual_ZN23QQmlAbstractColumnModel10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QQmlAbstractColumnModel10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQmlAbstractColumnModel::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#componentComplete
    """
    #  void QQmlAbstractColumnModel::componentComplete()
    ritual = 'ritual_ZN23QQmlAbstractColumnModel17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QQmlAbstractColumnModel17componentCompleteEv'
    self.uglySide.call(ritual)

  def fetchColumnMetadata(self) -> None:
    """
    Calls Qt's 'void QQmlAbstractColumnModel::fetchColumnMetadata()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractcolumnmodel.html#fetchColumnMetadata
    """
    #  void QQmlAbstractColumnModel::fetchColumnMetadata()
    self.uglySide.call(
        'ritual_ZN23QQmlAbstractColumnModel19fetchColumnMetadataEv',
    )

  @staticmethod
  def columns(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQmlTableModelColumn>
    QQmlAbstractColumnModel::columns()': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QQmlAbstractColumnModel.columns' has no cute function yet. Qt's "
        "'QQmlListProperty<QQmlTableModelColumn> "
        "QQmlAbstractColumnModel::columns()': gives a type Python has no "
        "way to take yet.")

  @staticmethod
  def validateRowsArgument(*__, **_) -> Never:
    """
    Qt's 'std::optional<QVariantList>
    QQmlAbstractColumnModel::validateRowsArgument(const QVariant &rows)
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlAbstractColumnModel.validateRowsArgument' has no cute "
        "function yet. Qt's 'std::optional<QVariantList> "
        "QQmlAbstractColumnModel::validateRowsArgument(const QVariant "
        "&rows) const': gives a type Python has no way to take yet.")
