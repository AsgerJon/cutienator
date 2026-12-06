"""
QQmlDelegateModelItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatemodel_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlDelegateModelItem to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QObject
from ..QtQml import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QDynamicMetaObjectData, QMetaObject
  from ..QtCore import QPersistentModelIndex, QVariant
  from ..QtQml import QQmlComponent
  from . import QQDMIncubationTask, QQmlAdaptorModel
  from . import QQmlDelegateModelAttached
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDynamicMetaObjectData = WAIT['QDynamicMetaObjectData']
  QPersistentModelIndex = WAIT['QPersistentModelIndex']
  QQDMIncubationTask = WAIT['QQDMIncubationTask']
  QQmlAdaptorModel = WAIT['QQmlAdaptorModel']
  QQmlComponent = WAIT['QQmlComponent']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlDelegateModelItem(QObject):
  """
  The cute side of Qt's QQmlDelegateModelItem: a plain Python object standing
  in front of one C++ QQmlDelegateModelItem.

  It is built on the cute 'QObject', as Qt's QQmlDelegateModelItem is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlDelegateModelItem that has a ritual and that
  Python can call so far, 53 names in all: 'metaObject', 'tr',
  'referenceObjectWeak', 'releaseObjectWeak', 'clearObjectWeakReferences',
  'isObjectReferenced', 'childContextObjectDestroyed', 'isScriptReferenced',
  'dispose', 'modelObject', 'destroyObject', 'destroyObjectLater',
  'dataForObject', 'modelRow', 'modelColumn', 'modelIndex',
  'hasValidModelIndex', 'setModelIndex', 'setPersistentModelIndex',
  'persistentModelIndex', 'usesStructuredModelData', 'get', 'setValue',
  'resolveIndex', 'get_model', 'get_groups', 'set_groups', 'get_member',
  'set_member', 'get_index', 'attached', 'disableStructuredModelData',
  'exchangeMetaObject', 'incubationTask', 'clearIncubationTask',
  'setIncubationTask', 'objectStrongRef', 'objectWeakRef', 'scriptRef',
  'object', 'setObject', 'delegate', 'setDelegate', 'groups', 'setGroups',
  'addGroups', 'removeGroups', 'clearGroups', 'modelIndexChanged',
  'rowChanged', 'columnChanged', 'referenceSript', 'releaseScript'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QQmlDelegateModelItem that Python
  can read are attributes, 12 in all: 'm_object', 'm_incubationTask',
  'm_delegate', 'm_groups', 'm_index', 'm_row', 'm_column',
  'm_objectStrongRef', 'm_objectWeakRef', 'm_scriptRef',
  'm_useStructuredModelData', 'm_persistentIndex'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlDelegateModelItem::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQmlDelegateModelItem::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlDelegateModelItem::QQmlDelegateModelItem(const
    QQmlRefPointer<QQmlDelegateModelItemMetaType> &metaType,
    QQmlAdaptorModel::Accessors *accessor, int modelIndex, int row, int
    column)': names 'QQmlRefPointer<QQmlDelegateModelItemMetaType>', which
    has no cute class yet.
  - Qt's 'QQmlDelegateModelItem::~QQmlDelegateModelItem()': the destructor:
    Python never removes a C++ QQmlDelegateModelItem.
  - Qt's 'int QQmlDelegateModelItem::groupIndex(Compositor::Group group)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlDelegateModelItem::initProxy()': gives a type Python has no way to
    take yet.
  - Qt's 'const QQmlRefPointer<QQmlContextData>
    &QQmlDelegateModelItem::contextData() const': gives
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'void QQmlDelegateModelItem::setContextData(const
    QQmlRefPointer<QQmlContextData> &contextData)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'const QQmlRefPointer<QQmlDelegateModelItemMetaType>
    &QQmlDelegateModelItem::metaType() const': gives
    'QQmlRefPointer<QQmlDelegateModelItemMetaType>', which has no cute class
    yet.
  - Qt's 'writes the data member QPointer<QObject>
    QQmlDelegateModelItem::m_object': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  3 of the 65 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlDelegateModelItem is created at the first use, not by
    'QQmlDelegateModelItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlDelegateModelItem.
  - Qt tells when it has removed the C++ QQmlDelegateModelItem. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQmlDelegateModelItem that has no cute function yet,
    '__init__', 'contextData', 'groupIndex', 'initProxy', 'metaType',
    'setContextData', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside QQmlDelegateModelItem, each a class in here
  #  as in C++.

  class ObjectReference(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlDelegateModelItem::ObjectReference: a plain
    Python object standing in front of one C++
    QQmlDelegateModelItem::ObjectReference.

    What exists
    -----------

    No function of Qt's QQmlDelegateModelItem::ObjectReference yet. It can be
    made from Python, in 1 way; see '__init__'. The data members of Qt's
    QQmlDelegateModelItem::ObjectReference that Python can read are
    attributes, 1 in all: 'item'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlDelegateModelItem::ObjectReference::~ObjectReference()': the
      destructor: Python never removes a C++
      QQmlDelegateModelItem::ObjectReference.

    What has no ritual
    ------------------

    4 of the 6 functions Qt declares: 4 forbidden.

    What to expect
    --------------

    - The C++ QQmlDelegateModelItem::ObjectReference is created at the first
      use, not by 'QQmlDelegateModelItem::ObjectReference(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QQmlDelegateModelItem::ObjectReference.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QQmlDelegateModelItem = WAIT['QQmlDelegateModelItem']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlDelegateModelItem::ObjectReference'

    #  What C++ makes a QQmlDelegateModelItem::ObjectReference of, unasked,
    #  where a QQmlDelegateModelItem::ObjectReference is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a QQmlDelegateModelItem::ObjectReference is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QQmlDelegateModelItem',)

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlDelegateModelItem::ObjectReference, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    item = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.GET
    def _getItem(self) -> Optional[QQmlDelegateModelItem]:
      """
      Reads Qt's data member 'QQmlDelegateModelItem *
      QQmlDelegateModelItem::ObjectReference::item'.
      """
      #  reads the data member QQmlDelegateModelItem *
      #      QQmlDelegateModelItem::ObjectReference::item
      address = self.uglySide.call(
          'ritual_get_21QQmlDelegateModelItem15ObjectReference4item',
      )
      return QQmlDelegateModelItem._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.SET
    def _setItem(self, value: QQmlDelegateModelItem) -> None:
      """
      Writes Qt's data member 'QQmlDelegateModelItem *
      QQmlDelegateModelItem::ObjectReference::item'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QQmlDelegateModelItem, NoneType)):
        raise TypeException('item', value, QQmlDelegateModelItem, NoneType)
      #  writes the data member QQmlDelegateModelItem *
      #      QQmlDelegateModelItem::ObjectReference::item
      self.uglySide.call(
          'ritual_set_21QQmlDelegateModelItem15ObjectReference4item',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QQmlDelegateModelItem)
    @overload(NoneType)
    def __init__(self, item: Optional[QQmlDelegateModelItem]) -> None:
      """
      Notes what was given, for Qt's
      'QQmlDelegateModelItem::ObjectReference::ObjectReference(
      QQmlDelegateModelItem *item)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldelegatemodelitem-objectreference.html

      Parameters
      ----------

      item : Optional[QQmlDelegateModelItem]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QQmlDelegateModelItem::ObjectReference::ObjectReference(
      #      QQmlDelegateModelItem *item)
      self._noteCreation(
          QQmlDelegateModelItem.ObjectReference, lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN21QQmlDelegateModelItem15ObjectReferenceC1EPS_',
              self._addressOf(item),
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

  class ObjectSpanReference(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlDelegateModelItem::ObjectSpanReference: a plain
    Python object standing in front of one C++
    QQmlDelegateModelItem::ObjectSpanReference.

    What exists
    -----------

    No function of Qt's QQmlDelegateModelItem::ObjectSpanReference yet. None
    can be made from Python: one comes out of a function of another class
    that gives one back.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlDelegateModelItem::ObjectSpanReference::ObjectSpanReference(
      QSpan<QQmlDelegateModelItem *const> span)': takes a type Python has no
      way to hand over yet.
    - Qt's
      'QQmlDelegateModelItem::ObjectSpanReference::~ObjectSpanReference()':
      the destructor: Python never removes a C++
      QQmlDelegateModelItem::ObjectSpanReference.

    What has no ritual
    ------------------

    4 of the 6 functions Qt declares: 4 forbidden.

    What to expect
    --------------

    - The C++ QQmlDelegateModelItem::ObjectSpanReference is created at the
      first use, not by 'QQmlDelegateModelItem::ObjectSpanReference(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++
      QQmlDelegateModelItem::ObjectSpanReference.
    - Each name of Qt's QQmlDelegateModelItem::ObjectSpanReference that has
      no cute function yet, '__init__', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlDelegateModelItem::ObjectSpanReference'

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
      Qt's 'QQmlDelegateModelItem::ObjectSpanReference::ObjectSpanReference(
      QSpan<QQmlDelegateModelItem *const> span)': takes a type Python has no
      way to hand over yet.
      """
      raise NotImplementedError(
          "'QQmlDelegateModelItem.ObjectSpanReference.__init__' has no cute "
          "function yet. Qt's "
          "'QQmlDelegateModelItem::ObjectSpanReference::ObjectSpanReference("
          "QSpan<QQmlDelegateModelItem *const> span)': takes a type Python "
          "has no way to hand over yet.")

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

  class ScriptReference(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlDelegateModelItem::ScriptReference: a plain
    Python object standing in front of one C++
    QQmlDelegateModelItem::ScriptReference.

    What exists
    -----------

    Every function of Qt's QQmlDelegateModelItem::ScriptReference that has a
    ritual and that Python can call so far, 1 name in all: 'data'. It can be
    made from Python, in 1 way; see '__init__'. The data members of Qt's
    QQmlDelegateModelItem::ScriptReference that Python can read are
    attributes, 1 in all: 'item'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlDelegateModelItem::ScriptReference::~ScriptReference()': the
      destructor: Python never removes a C++
      QQmlDelegateModelItem::ScriptReference.

    What has no ritual
    ------------------

    4 of the 7 functions Qt declares: 4 forbidden.

    What to expect
    --------------

    - The C++ QQmlDelegateModelItem::ScriptReference is created at the first
      use, not by 'QQmlDelegateModelItem::ScriptReference(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QQmlDelegateModelItem::ScriptReference.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QQmlDelegateModelItem = WAIT['QQmlDelegateModelItem']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlDelegateModelItem::ScriptReference'

    #  What C++ makes a QQmlDelegateModelItem::ScriptReference of, unasked,
    #  where a QQmlDelegateModelItem::ScriptReference is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a QQmlDelegateModelItem::ScriptReference is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QQmlDelegateModelItem',)

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlDelegateModelItem::ScriptReference, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    item = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.GET
    def _getItem(self) -> Optional[QQmlDelegateModelItem]:
      """
      Reads Qt's data member 'QQmlDelegateModelItem *
      QQmlDelegateModelItem::ScriptReference::item'.
      """
      #  reads the data member QQmlDelegateModelItem *
      #      QQmlDelegateModelItem::ScriptReference::item
      address = self.uglySide.call(
          'ritual_get_21QQmlDelegateModelItem15ScriptReference4item',
      )
      return QQmlDelegateModelItem._cuteAt(address)

    def data(self) -> Optional[QQmlDelegateModelItem]:
      """
      Calls Qt's 'QQmlDelegateModelItem
      *QQmlDelegateModelItem::ScriptReference::data() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldelegatemodelitem-scriptreference.html#data

      Returns
      -------

      Optional[QQmlDelegateModelItem]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  QQmlDelegateModelItem
      #      *QQmlDelegateModelItem::ScriptReference::data() const
      address = self.uglySide.call(
          'ritual_ZNK21QQmlDelegateModelItem15ScriptReference4dataEv',
      )
      return QQmlDelegateModelItem._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.SET
    def _setItem(self, value: QQmlDelegateModelItem) -> None:
      """
      Writes Qt's data member 'QQmlDelegateModelItem *
      QQmlDelegateModelItem::ScriptReference::item'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QQmlDelegateModelItem, NoneType)):
        raise TypeException('item', value, QQmlDelegateModelItem, NoneType)
      #  writes the data member QQmlDelegateModelItem *
      #      QQmlDelegateModelItem::ScriptReference::item
      self.uglySide.call(
          'ritual_set_21QQmlDelegateModelItem15ScriptReference4item',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QQmlDelegateModelItem)
    @overload(NoneType)
    def __init__(self, item: Optional[QQmlDelegateModelItem]) -> None:
      """
      Notes what was given, for Qt's
      'QQmlDelegateModelItem::ScriptReference::ScriptReference(
      QQmlDelegateModelItem *item)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldelegatemodelitem-scriptreference.html

      Parameters
      ----------

      item : Optional[QQmlDelegateModelItem]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QQmlDelegateModelItem::ScriptReference::ScriptReference(
      #      QQmlDelegateModelItem *item)
      self._noteCreation(
          QQmlDelegateModelItem.ScriptReference, lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN21QQmlDelegateModelItem15ScriptReferenceC1EPS_',
              self._addressOf(item),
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
    Calls Qt's 'QString QQmlDelegateModelItem::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#tr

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
    #  QString QQmlDelegateModelItem::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN21QQmlDelegateModelItem2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def dataForObject(
      object: Optional[QObject],
  ) -> Optional[QQmlDelegateModelItem]:
    """
    Calls Qt's 'QQmlDelegateModelItem
    *QQmlDelegateModelItem::dataForObject(QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#dataForObject

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlDelegateModelItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlDelegateModelItem *QQmlDelegateModelItem::dataForObject(QObject
    #      *object)
    address = Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN21QQmlDelegateModelItem13dataForObjectEP7QObject',
        CuteMixin._addressOf(object, 'QObject'),
    )
    return QQmlDelegateModelItem._cuteAt(address)

  @staticmethod
  @overload(
      WAIT['QV4.FunctionObject'], WAIT['QV4.Value'], WAIT['QV4.Value'], int,
  )
  @overload(WAIT['QV4.FunctionObject'], WAIT['QV4.Value'], NoneType, int)
  @overload(WAIT['QV4.FunctionObject'], NoneType, WAIT['QV4.Value'], int)
  @overload(WAIT['QV4.FunctionObject'], NoneType, NoneType, int)
  @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], int)
  @overload(NoneType, WAIT['QV4.Value'], NoneType, int)
  @overload(NoneType, NoneType, WAIT['QV4.Value'], int)
  @overload(NoneType, NoneType, NoneType, int)
  def get_model(
      b: Optional[QV4.FunctionObject],
      thisObject: Optional[QV4.Value],
      argv: Optional[QV4.Value],
      argc: int,
  ) -> int:
    """
    Calls Qt's 'QV4::ReturnedValue QQmlDelegateModelItem::get_model(const
    QV4::FunctionObject *a0, const QV4::Value *thisObject, const QV4::Value
    *argv, int argc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#get_model

    Parameters
    ----------

    b : Optional[QV4.FunctionObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    thisObject : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argv : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argc : int
      Passed on as it is.
    """
    #  QV4::ReturnedValue QQmlDelegateModelItem::get_model(const
    #      QV4::FunctionObject *a0, const QV4::Value *thisObject, const
    #      QV4::Value *argv, int argc)
    return Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN21QQmlDelegateModelItem9get_modelEPKN3QV414FunctionObject'
        'EPKNS0_5ValueES6_i',
        CuteMixin._addressOf(b), CuteMixin._addressOf(thisObject),
        CuteMixin._addressOf(argv), argc,
    )

  @staticmethod
  @overload(
      WAIT['QV4.FunctionObject'], WAIT['QV4.Value'], WAIT['QV4.Value'], int,
  )
  @overload(WAIT['QV4.FunctionObject'], WAIT['QV4.Value'], NoneType, int)
  @overload(WAIT['QV4.FunctionObject'], NoneType, WAIT['QV4.Value'], int)
  @overload(WAIT['QV4.FunctionObject'], NoneType, NoneType, int)
  @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], int)
  @overload(NoneType, WAIT['QV4.Value'], NoneType, int)
  @overload(NoneType, NoneType, WAIT['QV4.Value'], int)
  @overload(NoneType, NoneType, NoneType, int)
  def get_groups(
      b: Optional[QV4.FunctionObject],
      thisObject: Optional[QV4.Value],
      argv: Optional[QV4.Value],
      argc: int,
  ) -> int:
    """
    Calls Qt's 'QV4::ReturnedValue QQmlDelegateModelItem::get_groups(const
    QV4::FunctionObject *a0, const QV4::Value *thisObject, const QV4::Value
    *argv, int argc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#get_groups

    Parameters
    ----------

    b : Optional[QV4.FunctionObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    thisObject : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argv : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argc : int
      Passed on as it is.
    """
    #  QV4::ReturnedValue QQmlDelegateModelItem::get_groups(const
    #      QV4::FunctionObject *a0, const QV4::Value *thisObject, const
    #      QV4::Value *argv, int argc)
    return Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN21QQmlDelegateModelItem10get_groupsEPKN3QV414FunctionObje'
        'ctEPKNS0_5ValueES6_i',
        CuteMixin._addressOf(b), CuteMixin._addressOf(thisObject),
        CuteMixin._addressOf(argv), argc,
    )

  @staticmethod
  @overload(
      WAIT['QV4.FunctionObject'], WAIT['QV4.Value'], WAIT['QV4.Value'], int,
  )
  @overload(WAIT['QV4.FunctionObject'], WAIT['QV4.Value'], NoneType, int)
  @overload(WAIT['QV4.FunctionObject'], NoneType, WAIT['QV4.Value'], int)
  @overload(WAIT['QV4.FunctionObject'], NoneType, NoneType, int)
  @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], int)
  @overload(NoneType, WAIT['QV4.Value'], NoneType, int)
  @overload(NoneType, NoneType, WAIT['QV4.Value'], int)
  @overload(NoneType, NoneType, NoneType, int)
  def set_groups(
      b: Optional[QV4.FunctionObject],
      thisObject: Optional[QV4.Value],
      argv: Optional[QV4.Value],
      argc: int,
  ) -> int:
    """
    Calls Qt's 'QV4::ReturnedValue QQmlDelegateModelItem::set_groups(const
    QV4::FunctionObject *a0, const QV4::Value *thisObject, const QV4::Value
    *argv, int argc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#set_groups

    Parameters
    ----------

    b : Optional[QV4.FunctionObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    thisObject : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argv : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argc : int
      Passed on as it is.
    """
    #  QV4::ReturnedValue QQmlDelegateModelItem::set_groups(const
    #      QV4::FunctionObject *a0, const QV4::Value *thisObject, const
    #      QV4::Value *argv, int argc)
    return Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN21QQmlDelegateModelItem10set_groupsEPKN3QV414FunctionObje'
        'ctEPKNS0_5ValueES6_i',
        CuteMixin._addressOf(b), CuteMixin._addressOf(thisObject),
        CuteMixin._addressOf(argv), argc,
    )

  @staticmethod
  @overload(THIS, int, WAIT['QV4.Value'])
  @overload(NoneType, int, WAIT['QV4.Value'])
  def get_member(
      thisItem: Optional[QQmlDelegateModelItem],
      flag: int,
      a2: QV4.Value,
  ) -> int:
    """
    Calls Qt's 'QV4::ReturnedValue
    QQmlDelegateModelItem::get_member(QQmlDelegateModelItem *thisItem, uint
    flag, const QV4::Value &a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#get_member

    Parameters
    ----------

    thisItem : Optional[QQmlDelegateModelItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flag : int
      Passed on as it is.

    a2 : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.
    """
    #  QV4::ReturnedValue
    #      QQmlDelegateModelItem::get_member(QQmlDelegateModelItem *thisItem,
    #      uint flag, const QV4::Value &a2)
    return Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN21QQmlDelegateModelItem10get_memberEPS_jRKN3QV45ValueE',
        CuteMixin._addressOf(thisItem), flag, CuteMixin._valueOf(a2),
    )

  @staticmethod
  @overload(THIS, int, WAIT['QV4.Value'])
  @overload(NoneType, int, WAIT['QV4.Value'])
  def set_member(
      thisItem: Optional[QQmlDelegateModelItem],
      flag: int,
      arg: QV4.Value,
  ) -> int:
    """
    Calls Qt's 'QV4::ReturnedValue
    QQmlDelegateModelItem::set_member(QQmlDelegateModelItem *thisItem, uint
    flag, const QV4::Value &arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#set_member

    Parameters
    ----------

    thisItem : Optional[QQmlDelegateModelItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flag : int
      Passed on as it is.

    arg : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.
    """
    #  QV4::ReturnedValue
    #      QQmlDelegateModelItem::set_member(QQmlDelegateModelItem *thisItem,
    #      uint flag, const QV4::Value &arg)
    return Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN21QQmlDelegateModelItem10set_memberEPS_jRKN3QV45ValueE',
        CuteMixin._addressOf(thisItem), flag, CuteMixin._valueOf(arg),
    )

  @staticmethod
  @overload(THIS, int, WAIT['QV4.Value'])
  @overload(NoneType, int, WAIT['QV4.Value'])
  def get_index(
      thisItem: Optional[QQmlDelegateModelItem],
      flag: int,
      arg: QV4.Value,
  ) -> int:
    """
    Calls Qt's 'QV4::ReturnedValue
    QQmlDelegateModelItem::get_index(QQmlDelegateModelItem *thisItem, uint
    flag, const QV4::Value &arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#get_index

    Parameters
    ----------

    thisItem : Optional[QQmlDelegateModelItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flag : int
      Passed on as it is.

    arg : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.
    """
    #  QV4::ReturnedValue
    #      QQmlDelegateModelItem::get_index(QQmlDelegateModelItem *thisItem,
    #      uint flag, const QV4::Value &arg)
    return Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN21QQmlDelegateModelItem9get_indexEPS_jRKN3QV45ValueE',
        CuteMixin._addressOf(thisItem), flag, CuteMixin._valueOf(arg),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDelegateModelItem'
  #  The signals Qt declares in QQmlDelegateModelItem, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('modelIndexChanged', 'rowChanged', 'columnChanged')

  #  A C++ QQmlDelegateModelItem Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlDelegateModelItem'

  #  The functions Qt calls itself that QQmlDelegateModelItem is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'resolveIndex': (
          'bool QQmlDelegateModelItem::resolveIndex(const QQmlAdaptorModel '
          '&, int)',
      ),
      'initProxy': (
          'QQmlRefPointer<QQmlContextData> '
          'QQmlDelegateModelItem::initProxy()',
      ),
  }

  #  The functions Qt calls itself that QQmlDelegateModelItem is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setModelIndex': (
          ('_ZN21QQmlDelegateModelItem13setModelIndexEiiib',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('bool', 'number', ''),
           )),
      ),
      'get': (
          ('_ZN21QQmlDelegateModelItem3getEv',
           ('unsigned long long', 'number', ''),
           ()),
      ),
      'setValue': (
          ('_ZN21QQmlDelegateModelItem8setValueERK7QStringRK8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlDelegateModelItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_object = Field()
  m_incubationTask = Field()
  m_delegate = Field()
  m_groups = Field()
  m_index = Field()
  m_row = Field()
  m_column = Field()
  m_objectStrongRef = Field()
  m_objectWeakRef = Field()
  m_scriptRef = Field()
  m_useStructuredModelData = Field()
  m_persistentIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_object.GET
  def _getM_object(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QQmlDelegateModelItem::m_object'.
    """
    #  reads the data member QPointer<QObject>
    #      QQmlDelegateModelItem::m_object
    address = self.uglySide.call(
        'ritual_get_21QQmlDelegateModelItem8m_object',
    )
    return QObject._cuteAt(address)

  @m_incubationTask.GET
  def _getM_incubationTask(self) -> Optional[QQDMIncubationTask]:
    """
    Reads Qt's data member 'QQDMIncubationTask *
    QQmlDelegateModelItem::m_incubationTask'.
    """
    #  reads the data member QQDMIncubationTask *
    #      QQmlDelegateModelItem::m_incubationTask
    address = self.uglySide.call(
        'ritual_get_21QQmlDelegateModelItem16m_incubationTask',
    )
    from . import QQDMIncubationTask
    return QQDMIncubationTask._cuteAt(address)

  @m_delegate.GET
  def _getM_delegate(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQmlDelegateModelItem::m_delegate'.
    """
    #  reads the data member QQmlComponent *
    #      QQmlDelegateModelItem::m_delegate
    address = self.uglySide.call(
        'ritual_get_21QQmlDelegateModelItem10m_delegate',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @m_groups.GET
  def _getM_groups(self) -> int:
    """
    Reads Qt's data member 'int QQmlDelegateModelItem::m_groups'.
    """
    #  reads the data member int QQmlDelegateModelItem::m_groups
    return self.uglySide.call('ritual_get_21QQmlDelegateModelItem8m_groups')

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int QQmlDelegateModelItem::m_index'.
    """
    #  reads the data member int QQmlDelegateModelItem::m_index
    return self.uglySide.call('ritual_get_21QQmlDelegateModelItem7m_index')

  @m_row.GET
  def _getM_row(self) -> int:
    """
    Reads Qt's data member 'int QQmlDelegateModelItem::m_row'.
    """
    #  reads the data member int QQmlDelegateModelItem::m_row
    return self.uglySide.call('ritual_get_21QQmlDelegateModelItem5m_row')

  @m_column.GET
  def _getM_column(self) -> int:
    """
    Reads Qt's data member 'int QQmlDelegateModelItem::m_column'.
    """
    #  reads the data member int QQmlDelegateModelItem::m_column
    return self.uglySide.call('ritual_get_21QQmlDelegateModelItem8m_column')

  @m_objectStrongRef.GET
  def _getM_objectStrongRef(self) -> int:
    """
    Reads Qt's data member 'quint16
    QQmlDelegateModelItem::m_objectStrongRef'.
    """
    #  reads the data member quint16 QQmlDelegateModelItem::m_objectStrongRef
    return self.uglySide.call(
        'ritual_get_21QQmlDelegateModelItem17m_objectStrongRef',
    )

  @m_objectWeakRef.GET
  def _getM_objectWeakRef(self) -> int:
    """
    Reads Qt's data member 'quint16 QQmlDelegateModelItem::m_objectWeakRef'.
    """
    #  reads the data member quint16 QQmlDelegateModelItem::m_objectWeakRef
    return self.uglySide.call(
        'ritual_get_21QQmlDelegateModelItem15m_objectWeakRef',
    )

  @m_scriptRef.GET
  def _getM_scriptRef(self) -> int:
    """
    Reads Qt's data member 'quint16 QQmlDelegateModelItem::m_scriptRef'.
    """
    #  reads the data member quint16 QQmlDelegateModelItem::m_scriptRef
    return self.uglySide.call(
        'ritual_get_21QQmlDelegateModelItem11m_scriptRef',
    )

  @m_useStructuredModelData.GET
  def _getM_useStructuredModelData(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlDelegateModelItem::m_useStructuredModelData'.
    """
    #  reads the data member bool
    #      QQmlDelegateModelItem::m_useStructuredModelData
    return self.uglySide.call(
        'ritual_get_21QQmlDelegateModelItem24m_useStructuredModelData',
    )

  @m_persistentIndex.GET
  def _getM_persistentIndex(self) -> QPersistentModelIndex:
    """
    Reads Qt's data member 'QPersistentModelIndex
    QQmlDelegateModelItem::m_persistentIndex' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlDelegateModelItem. It keeps this object alive while it is held.
    """
    #  reads the data member QPersistentModelIndex
    #      QQmlDelegateModelItem::m_persistentIndex
    address = self.uglySide.call(
        'ritual_get_21QQmlDelegateModelItem17m_persistentIndex',
    )
    from ..QtCore import QPersistentModelIndex
    return QPersistentModelIndex._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlDelegateModelItem::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlDelegateModelItem::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isObjectReferenced(self) -> bool:
    """
    Calls Qt's 'bool QQmlDelegateModelItem::isObjectReferenced() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#isObjectReferenced
    """
    #  bool QQmlDelegateModelItem::isObjectReferenced() const
    return self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem18isObjectReferencedEv',
    )

  def isScriptReferenced(self) -> bool:
    """
    Calls Qt's 'bool QQmlDelegateModelItem::isScriptReferenced() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#isScriptReferenced
    """
    #  bool QQmlDelegateModelItem::isScriptReferenced() const
    return self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem18isScriptReferencedEv',
    )

  def modelRow(self) -> int:
    """
    Calls Qt's 'int QQmlDelegateModelItem::modelRow() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#modelRow
    """
    #  int QQmlDelegateModelItem::modelRow() const
    return self.uglySide.call('ritual_ZNK21QQmlDelegateModelItem8modelRowEv')

  def modelColumn(self) -> int:
    """
    Calls Qt's 'int QQmlDelegateModelItem::modelColumn() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#modelColumn
    """
    #  int QQmlDelegateModelItem::modelColumn() const
    return self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem11modelColumnEv',
    )

  def modelIndex(self) -> int:
    """
    Calls Qt's 'int QQmlDelegateModelItem::modelIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#modelIndex
    """
    #  int QQmlDelegateModelItem::modelIndex() const
    return self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem10modelIndexEv',
    )

  def hasValidModelIndex(self) -> bool:
    """
    Calls Qt's 'bool QQmlDelegateModelItem::hasValidModelIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#hasValidModelIndex
    """
    #  bool QQmlDelegateModelItem::hasValidModelIndex() const
    return self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem18hasValidModelIndexEv',
    )

  def persistentModelIndex(self) -> QPersistentModelIndex:
    """
    Calls Qt's 'QPersistentModelIndex
    QQmlDelegateModelItem::persistentModelIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#persistentModelIndex

    Returns
    -------

    QPersistentModelIndex
      A new cute QPersistentModelIndex around the copy Qt gave back. Python
      owns it.
    """
    #  QPersistentModelIndex QQmlDelegateModelItem::persistentModelIndex()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem20persistentModelIndexEv',
    )
    from ..QtCore import QPersistentModelIndex
    return QPersistentModelIndex._cuteOwning(address)

  def usesStructuredModelData(self) -> bool:
    """
    Calls Qt's 'bool QQmlDelegateModelItem::usesStructuredModelData() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#usesStructuredModelData
    """
    #  bool QQmlDelegateModelItem::usesStructuredModelData() const
    return self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem23usesStructuredModelDataEv',
    )

  def attached(self) -> Optional[QQmlDelegateModelAttached]:
    """
    Calls Qt's 'QQmlDelegateModelAttached *QQmlDelegateModelItem::attached()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#attached

    Returns
    -------

    Optional[QQmlDelegateModelAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlDelegateModelAttached *QQmlDelegateModelItem::attached() const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem8attachedEv',
    )
    from . import QQmlDelegateModelAttached
    return QQmlDelegateModelAttached._cuteAt(address)

  def incubationTask(self) -> Optional[QQDMIncubationTask]:
    """
    Calls Qt's 'QQDMIncubationTask *QQmlDelegateModelItem::incubationTask()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#incubationTask

    Returns
    -------

    Optional[QQDMIncubationTask]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQDMIncubationTask *QQmlDelegateModelItem::incubationTask() const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem14incubationTaskEv',
    )
    from . import QQDMIncubationTask
    return QQDMIncubationTask._cuteAt(address)

  def objectStrongRef(self) -> int:
    """
    Calls Qt's 'quint16 QQmlDelegateModelItem::objectStrongRef() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#objectStrongRef
    """
    #  quint16 QQmlDelegateModelItem::objectStrongRef() const
    return self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem15objectStrongRefEv',
    )

  def objectWeakRef(self) -> int:
    """
    Calls Qt's 'quint16 QQmlDelegateModelItem::objectWeakRef() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#objectWeakRef
    """
    #  quint16 QQmlDelegateModelItem::objectWeakRef() const
    return self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem13objectWeakRefEv',
    )

  def scriptRef(self) -> int:
    """
    Calls Qt's 'quint16 QQmlDelegateModelItem::scriptRef() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#scriptRef
    """
    #  quint16 QQmlDelegateModelItem::scriptRef() const
    return self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem9scriptRefEv',
    )

  def object(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlDelegateModelItem::object() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#object

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlDelegateModelItem::object() const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem6objectEv',
    )
    return QObject._cuteAt(address)

  def delegate(self) -> Optional[QQmlComponent]:
    """
    Calls Qt's 'QQmlComponent *QQmlDelegateModelItem::delegate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#delegate

    Returns
    -------

    Optional[QQmlComponent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlComponent *QQmlDelegateModelItem::delegate() const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlDelegateModelItem8delegateEv',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  def groups(self) -> int:
    """
    Calls Qt's 'int QQmlDelegateModelItem::groups() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#groups
    """
    #  int QQmlDelegateModelItem::groups() const
    return self.uglySide.call('ritual_ZNK21QQmlDelegateModelItem6groupsEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_incubationTask.SET
  def _setM_incubationTask(self, value: QQDMIncubationTask) -> None:
    """
    Writes Qt's data member 'QQDMIncubationTask *
    QQmlDelegateModelItem::m_incubationTask'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQDMIncubationTask
    if not isinstance(value, (QQDMIncubationTask, NoneType)):
      raise TypeException(
          'm_incubationTask', value, QQDMIncubationTask, NoneType)
    #  writes the data member QQDMIncubationTask *
    #      QQmlDelegateModelItem::m_incubationTask
    self.uglySide.call(
        'ritual_set_21QQmlDelegateModelItem16m_incubationTask',
        self._addressOf(value),
    )

  @m_delegate.SET
  def _setM_delegate(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQmlDelegateModelItem::m_delegate'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('m_delegate', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQmlDelegateModelItem::m_delegate
    self.uglySide.call(
        'ritual_set_21QQmlDelegateModelItem10m_delegate',
        self._addressOf(value),
    )

  @m_groups.SET
  def _setM_groups(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlDelegateModelItem::m_groups'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_groups', value, int)
    #  writes the data member int QQmlDelegateModelItem::m_groups
    self.uglySide.call('ritual_set_21QQmlDelegateModelItem8m_groups', value)

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlDelegateModelItem::m_index'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int QQmlDelegateModelItem::m_index
    self.uglySide.call('ritual_set_21QQmlDelegateModelItem7m_index', value)

  @m_row.SET
  def _setM_row(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlDelegateModelItem::m_row'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_row', value, int)
    #  writes the data member int QQmlDelegateModelItem::m_row
    self.uglySide.call('ritual_set_21QQmlDelegateModelItem5m_row', value)

  @m_column.SET
  def _setM_column(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlDelegateModelItem::m_column'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_column', value, int)
    #  writes the data member int QQmlDelegateModelItem::m_column
    self.uglySide.call('ritual_set_21QQmlDelegateModelItem8m_column', value)

  @m_objectStrongRef.SET
  def _setM_objectStrongRef(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QQmlDelegateModelItem::m_objectStrongRef'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_objectStrongRef', value, int)
    #  writes the data member quint16
    #      QQmlDelegateModelItem::m_objectStrongRef
    self.uglySide.call(
        'ritual_set_21QQmlDelegateModelItem17m_objectStrongRef', value,
    )

  @m_objectWeakRef.SET
  def _setM_objectWeakRef(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QQmlDelegateModelItem::m_objectWeakRef'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_objectWeakRef', value, int)
    #  writes the data member quint16 QQmlDelegateModelItem::m_objectWeakRef
    self.uglySide.call(
        'ritual_set_21QQmlDelegateModelItem15m_objectWeakRef', value,
    )

  @m_scriptRef.SET
  def _setM_scriptRef(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QQmlDelegateModelItem::m_scriptRef'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_scriptRef', value, int)
    #  writes the data member quint16 QQmlDelegateModelItem::m_scriptRef
    self.uglySide.call(
        'ritual_set_21QQmlDelegateModelItem11m_scriptRef', value,
    )

  @m_useStructuredModelData.SET
  def _setM_useStructuredModelData(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlDelegateModelItem::m_useStructuredModelData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useStructuredModelData', value, bool)
    #  writes the data member bool
    #      QQmlDelegateModelItem::m_useStructuredModelData
    self.uglySide.call(
        'ritual_set_21QQmlDelegateModelItem24m_useStructuredModelData',
        value,
    )

  @m_persistentIndex.SET
  def _setM_persistentIndex(self, value: QPersistentModelIndex) -> None:
    """
    Writes Qt's data member 'QPersistentModelIndex
    QQmlDelegateModelItem::m_persistentIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if not isinstance(value, QPersistentModelIndex):
      raise TypeException('m_persistentIndex', value, QPersistentModelIndex)
    #  writes the data member QPersistentModelIndex
    #      QQmlDelegateModelItem::m_persistentIndex
    self.uglySide.call(
        'ritual_set_21QQmlDelegateModelItem17m_persistentIndex',
        self._valueOf(value),
    )

  @overload(int, int, int)
  @overload(int, int, int, bool)
  def setModelIndex(
      self,
      idx: int,
      newRow: int,
      newColumn: int,
      alwaysEmit: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::setModelIndex(int idx, int
    newRow, int newColumn, bool alwaysEmit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#setModelIndex

    Parameters
    ----------

    idx : int
      Passed on as it is.

    newRow : int
      Passed on as it is.

    newColumn : int
      Passed on as it is.

    alwaysEmit : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQmlDelegateModelItem::setModelIndex(int idx, int newRow, int
    #      newColumn, bool alwaysEmit)
    ritual = 'ritual_ZN21QQmlDelegateModelItem13setModelIndexEiiib'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQmlDelegateModelItem13setModelIndexEiiib'
    self.uglySide.call(ritual, idx, newRow, newColumn, alwaysEmit)

  @overload(QPersistentModelIndex)
  def setPersistentModelIndex(self, index: QPersistentModelIndex) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::setPersistentModelIndex(const
    QPersistentModelIndex &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#setPersistentModelIndex

    Parameters
    ----------

    index : QPersistentModelIndex
      Passed on as a value: Qt reads the C++ QPersistentModelIndex, which
      stays Python's own.
    """
    #  void QQmlDelegateModelItem::setPersistentModelIndex(const
    #      QPersistentModelIndex &index)
    self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem23setPersistentModelIndexERK21QPer'
        'sistentModelIndex',
        self._valueOf(index),
    )

  @overload(str, QVariant)
  def setValue(self, role: str, value: QVariant) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::setValue(const QString &role,
    const QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#setValue

    Parameters
    ----------

    role : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQmlDelegateModelItem::setValue(const QString &role, const
    #      QVariant &value)
    ritual = (
        'ritual_ZN21QQmlDelegateModelItem8setValueERK7QStringRK8QVariant')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQmlDelegateModelItem8setValueERK7QStringRK8QVari'
          'ant')
    self.uglySide.call(ritual, role, self._valueOf(value))

  @overload(QQDMIncubationTask)
  @overload(NoneType)
  def setIncubationTask(
      self,
      incubationTask: Optional[QQDMIncubationTask],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlDelegateModelItem::setIncubationTask(QQDMIncubationTask
    *incubationTask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#setIncubationTask

    Parameters
    ----------

    incubationTask : Optional[QQDMIncubationTask]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelItem::setIncubationTask(QQDMIncubationTask
    #      *incubationTask)
    self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem17setIncubationTaskEP18QQDMIncubat'
        'ionTask',
        self._addressOf(incubationTask),
    )

  @overload(QObject)
  @overload(NoneType)
  def setObject(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::setObject(QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#setObject

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelItem::setObject(QObject *object)
    self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem9setObjectEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(QQmlComponent)
  @overload(NoneType)
  def setDelegate(self, delegate: Optional[QQmlComponent]) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::setDelegate(QQmlComponent
    *delegate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#setDelegate

    Parameters
    ----------

    delegate : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelItem::setDelegate(QQmlComponent *delegate)
    self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem11setDelegateEP13QQmlComponent',
        self._addressOf(delegate),
    )

  @overload(int)
  def setGroups(self, groups: int) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::setGroups(int groups)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#setGroups

    Parameters
    ----------

    groups : int
      Passed on as it is.
    """
    #  void QQmlDelegateModelItem::setGroups(int groups)
    self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem9setGroupsEi', groups,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQmlDelegateModelItem::QQmlDelegateModelItem(const
    QQmlRefPointer<QQmlDelegateModelItemMetaType> &metaType,
    QQmlAdaptorModel::Accessors *accessor, int modelIndex, int row, int
    column)': names 'QQmlRefPointer<QQmlDelegateModelItemMetaType>', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelItem.__init__' has no cute function yet. Qt's "
        "'QQmlDelegateModelItem::QQmlDelegateModelItem(const "
        "QQmlRefPointer<QQmlDelegateModelItemMetaType> &metaType, "
        "QQmlAdaptorModel::Accessors *accessor, int modelIndex, int row, "
        "int column)': names "
        "'QQmlRefPointer<QQmlDelegateModelItemMetaType>', which has no cute "
        "class yet.")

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

  def referenceObjectWeak(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlDelegateModelItem::referenceObjectWeak()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#referenceObjectWeak

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlDelegateModelItem::referenceObjectWeak()
    address = self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem19referenceObjectWeakEv',
    )
    return QObject._cuteAt(address)

  def releaseObjectWeak(self) -> bool:
    """
    Calls Qt's 'bool QQmlDelegateModelItem::releaseObjectWeak()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#releaseObjectWeak
    """
    #  bool QQmlDelegateModelItem::releaseObjectWeak()
    return self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem17releaseObjectWeakEv',
    )

  def clearObjectWeakReferences(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::clearObjectWeakReferences()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html
    """
    #  void QQmlDelegateModelItem::clearObjectWeakReferences()
    self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem25clearObjectWeakReferencesEv',
    )

  @overload(QObject)
  @overload(NoneType)
  def childContextObjectDestroyed(
      self,
      childContextObject: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlDelegateModelItem::childContextObjectDestroyed(QObject
    *childContextObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html

    Parameters
    ----------

    childContextObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelItem::childContextObjectDestroyed(QObject
    #      *childContextObject)
    self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem27childContextObjectDestroyedEP7QO'
        'bject',
        self._addressOf(childContextObject, 'QObject'),
    )

  def dispose(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::dispose()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#dispose
    """
    #  void QQmlDelegateModelItem::dispose()
    self.uglySide.call('ritual_ZN21QQmlDelegateModelItem7disposeEv')

  def modelObject(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlDelegateModelItem::modelObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#modelObject

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlDelegateModelItem::modelObject()
    address = self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem11modelObjectEv',
    )
    return QObject._cuteAt(address)

  def destroyObject(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::destroyObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#destroyObject
    """
    #  void QQmlDelegateModelItem::destroyObject()
    self.uglySide.call('ritual_ZN21QQmlDelegateModelItem13destroyObjectEv')

  def destroyObjectLater(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::destroyObjectLater()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#destroyObjectLater
    """
    #  void QQmlDelegateModelItem::destroyObjectLater()
    self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem18destroyObjectLaterEv',
    )

  def get(self) -> int:
    """
    Calls Qt's 'QV4::ReturnedValue QQmlDelegateModelItem::get()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#get
    """
    #  QV4::ReturnedValue QQmlDelegateModelItem::get()
    ritual = 'ritual_ZN21QQmlDelegateModelItem3getEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQmlDelegateModelItem3getEv'
    return self.uglySide.call(ritual)

  @overload(QQmlAdaptorModel, int)
  def resolveIndex(self, a0: QQmlAdaptorModel, idx: int) -> bool:
    """
    Calls Qt's 'bool QQmlDelegateModelItem::resolveIndex(const
    QQmlAdaptorModel &a0, int a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#resolveIndex

    Parameters
    ----------

    a0 : QQmlAdaptorModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    idx : int
      Passed on as it is.
    """
    #  bool QQmlDelegateModelItem::resolveIndex(const QQmlAdaptorModel &a0,
    #      int a1)
    ritual = (
        'ritual_ZN21QQmlDelegateModelItem12resolveIndexERK16QQmlAdaptorMode'
        'li')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQmlDelegateModelItem12resolveIndexERK16QQmlAdapt'
          'orModeli')
    return self.uglySide.call(ritual, self._addressOf(a0), idx)

  def disableStructuredModelData(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::disableStructuredModelData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html
    """
    #  void QQmlDelegateModelItem::disableStructuredModelData()
    self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem26disableStructuredModelDataEv',
    )

  @overload(QDynamicMetaObjectData)
  @overload(NoneType)
  def exchangeMetaObject(
      self,
      metaObject: Optional[QDynamicMetaObjectData],
  ) -> Optional[QDynamicMetaObjectData]:
    """
    Calls Qt's 'QDynamicMetaObjectData
    *QQmlDelegateModelItem::exchangeMetaObject(QDynamicMetaObjectData
    *metaObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#exchangeMetaObject

    Parameters
    ----------

    metaObject : Optional[QDynamicMetaObjectData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QDynamicMetaObjectData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDynamicMetaObjectData
    #      *QQmlDelegateModelItem::exchangeMetaObject(QDynamicMetaObjectData
    #      *metaObject)
    address = self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem18exchangeMetaObjectEP22QDynamicMe'
        'taObjectData',
        self._addressOf(metaObject, 'QDynamicMetaObjectData'),
    )
    from ..QtCore import QDynamicMetaObjectData
    return QDynamicMetaObjectData._cuteAt(address)

  def clearIncubationTask(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::clearIncubationTask()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#clearIncubationTask
    """
    #  void QQmlDelegateModelItem::clearIncubationTask()
    self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem19clearIncubationTaskEv',
    )

  @overload(int)
  def addGroups(self, groups: int) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::addGroups(int groups)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#addGroups

    Parameters
    ----------

    groups : int
      Passed on as it is.
    """
    #  void QQmlDelegateModelItem::addGroups(int groups)
    self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem9addGroupsEi', groups,
    )

  @overload(int)
  def removeGroups(self, groups: int) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::removeGroups(int groups)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#removeGroups

    Parameters
    ----------

    groups : int
      Passed on as it is.
    """
    #  void QQmlDelegateModelItem::removeGroups(int groups)
    self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem12removeGroupsEi', groups,
    )

  def clearGroups(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::clearGroups()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#clearGroups
    """
    #  void QQmlDelegateModelItem::clearGroups()
    self.uglySide.call('ritual_ZN21QQmlDelegateModelItem11clearGroupsEv')

  def modelIndexChanged(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::modelIndexChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#modelIndexChanged
    """
    #  void QQmlDelegateModelItem::modelIndexChanged()
    self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem17modelIndexChangedEv',
    )

  def rowChanged(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::rowChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#rowChanged
    """
    #  void QQmlDelegateModelItem::rowChanged()
    self.uglySide.call('ritual_ZN21QQmlDelegateModelItem10rowChangedEv')

  def columnChanged(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::columnChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#columnChanged
    """
    #  void QQmlDelegateModelItem::columnChanged()
    self.uglySide.call('ritual_ZN21QQmlDelegateModelItem13columnChangedEv')

  def referenceSript(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelItem::referenceSript()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#referenceSript
    """
    #  void QQmlDelegateModelItem::referenceSript()
    self.uglySide.call('ritual_ZN21QQmlDelegateModelItem14referenceSriptEv')

  def releaseScript(self) -> bool:
    """
    Calls Qt's 'bool QQmlDelegateModelItem::releaseScript()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelitem.html#releaseScript
    """
    #  bool QQmlDelegateModelItem::releaseScript()
    return self.uglySide.call(
        'ritual_ZN21QQmlDelegateModelItem13releaseScriptEv',
    )

  @staticmethod
  def contextData(*__, **_) -> Never:
    """
    Qt's 'const QQmlRefPointer<QQmlContextData>
    &QQmlDelegateModelItem::contextData() const': gives
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelItem.contextData' has no cute function yet. Qt's "
        "'const QQmlRefPointer<QQmlContextData> "
        "&QQmlDelegateModelItem::contextData() const': gives "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  @staticmethod
  def groupIndex(*__, **_) -> Never:
    """
    Qt's 'int QQmlDelegateModelItem::groupIndex(Compositor::Group group)':
    takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelItem.groupIndex' has no cute function yet. Qt's "
        "'int QQmlDelegateModelItem::groupIndex(Compositor::Group group)': "
        "takes a type Python has no way to hand over yet.")

  @staticmethod
  def initProxy(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlDelegateModelItem::initProxy()': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelItem.initProxy' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlContextData> "
        "QQmlDelegateModelItem::initProxy()': gives a type Python has no "
        "way to take yet.")

  @staticmethod
  def metaType(*__, **_) -> Never:
    """
    Qt's 'const QQmlRefPointer<QQmlDelegateModelItemMetaType>
    &QQmlDelegateModelItem::metaType() const': gives
    'QQmlRefPointer<QQmlDelegateModelItemMetaType>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelItem.metaType' has no cute function yet. Qt's "
        "'const QQmlRefPointer<QQmlDelegateModelItemMetaType> "
        "&QQmlDelegateModelItem::metaType() const': gives "
        "'QQmlRefPointer<QQmlDelegateModelItemMetaType>', which has no cute "
        "class yet.")

  @staticmethod
  def setContextData(*__, **_) -> Never:
    """
    Qt's 'void QQmlDelegateModelItem::setContextData(const
    QQmlRefPointer<QQmlContextData> &contextData)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelItem.setContextData' has no cute function yet. "
        "Qt's 'void QQmlDelegateModelItem::setContextData(const "
        "QQmlRefPointer<QQmlContextData> &contextData)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")


#  Qt's 'QList<QQmlDelegateModelItem *>': the list of QQmlDelegateModelItem,
#  which 'QList[QQmlDelegateModelItem]' gives. It is made here, so that there
#  is one as soon as there can be a QQmlDelegateModelItem.
QList.createSpecialization(
    QQmlDelegateModelItem, 'address',
    make='ritual_list_make_QQmlDelegateModelItem_ptr',
    add='ritual_list_add_QQmlDelegateModelItem_ptr',
    size='ritual_list_size_QQmlDelegateModelItem_ptr',
    at='ritual_list_at_QQmlDelegateModelItem_ptr',
    drop='ritual_list_drop_QQmlDelegateModelItem_ptr',
)


#  Qt's 'QHash<int, QQmlDelegateModelItem *>', which 'QHash[int,
#  QQmlDelegateModelItem]' gives. It is completed here, in the file of the
#  class whose rituals it has.
QHash.createSpecialization(
    int, QQmlDelegateModelItem, 'address',
    make='ritual_map_make_QHash_int_QQmlDelegateModelItem_ptr',
    put='ritual_map_put_QHash_int_QQmlDelegateModelItem_ptr',
    size='ritual_map_size_QHash_int_QQmlDelegateModelItem_ptr',
    key='ritual_map_key_QHash_int_QQmlDelegateModelItem_ptr',
    value='ritual_map_value_QHash_int_QQmlDelegateModelItem_ptr',
    has='ritual_map_has_QHash_int_QQmlDelegateModelItem_ptr',
    get='ritual_map_get_QHash_int_QQmlDelegateModelItem_ptr',
    drop='ritual_map_drop_QHash_int_QQmlDelegateModelItem_ptr',
)
