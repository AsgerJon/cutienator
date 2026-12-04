"""
QQmlAdaptorModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmladaptormodel_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlAdaptorModel to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQml import QQmlPropertyCache
from . import QQmlDelegateModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QAbstractItemModel, QByteArray, QTypeRevision
  from ..QtCore import QVariant
  from ..QtQml import QQmlGuardImpl
  from . import QQmlDelegateModelItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QQmlDelegateModelItem = WAIT['QQmlDelegateModelItem']
  QQmlGuardImpl = WAIT['QQmlGuardImpl']
  QTypeRevision = WAIT['QTypeRevision']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlAdaptorModel(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlAdaptorModel: a plain Python object standing in
  front of one C++ QQmlAdaptorModel.

  What exists
  -----------

  Every function of Qt's QQmlAdaptorModel that has a ritual and that Python
  can call so far, 22 names in all: 'model', 'setModel', 'invalidateModel',
  'isValid', 'count', 'rowCount', 'columnCount', 'rowAt', 'columnAt',
  'indexAt', 'useImportVersion', 'adaptsAim', 'aim', 'value',
  'hasProxyObject', 'notify', 'replaceWatchedRoles', 'modelIndex',
  'parentModelIndex', 'canFetchMore', 'fetchMore', 'objectDestroyedImpl'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlAdaptorModel that Python can read are attributes, 6 in all:
  'accessors', 'rootIndex', 'list', 'modelStrongReference',
  'modelItemRevision', 'delegateModelAccess'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlAdaptorModel::~QQmlAdaptorModel()': the destructor: Python
    never removes a C++ QQmlAdaptorModel.
  - Qt's 'const QAbstractItemModel *QQmlAdaptorModel::aim() const': takes in
    Python what 'QAbstractItemModel *QQmlAdaptorModel::aim()' takes.
  - Qt's 'QQmlDelegateModelItem *QQmlAdaptorModel::createItem(const
    QQmlRefPointer<QQmlDelegateModelItemMetaType> &metaType, int index)':
    names 'QQmlRefPointer<QQmlDelegateModelItemMetaType>', which has no cute
    class yet.

  What to expect
  --------------

  - The C++ QQmlAdaptorModel is created at the first use, not by
    'QQmlAdaptorModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlAdaptorModel.
  - Each name of Qt's QQmlAdaptorModel that has no cute function yet,
    'createItem', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The classes Qt writes inside QQmlAdaptorModel, each a class in here as
  #  in C++.

  class Accessors(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlAdaptorModel::Accessors: a plain Python object
    standing in front of one C++ QQmlAdaptorModel::Accessors.

    What exists
    -----------

    Every function of Qt's QQmlAdaptorModel::Accessors that has a ritual and
    that Python can call so far, 10 names in all: 'rowCount', 'columnCount',
    'cleanup', 'value', 'notify', 'replaceWatchedRoles', 'parentModelIndex',
    'modelIndex', 'canFetchMore', 'fetchMore'. It can be made from Python, in
    1 way; see '__init__'. The data members of Qt's
    QQmlAdaptorModel::Accessors that Python can read are attributes, 1 in
    all: 'propertyCache'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlAdaptorModel::Accessors::~Accessors()': the destructor:
      Python never removes a C++ QQmlAdaptorModel::Accessors.
    - Qt's 'QQmlDelegateModelItem
      *QQmlAdaptorModel::Accessors::createItem(QQmlAdaptorModel &a0, const
      QQmlRefPointer<QQmlDelegateModelItemMetaType> &a1, int a2, int a3, int
      a4)': names 'QQmlRefPointer<QQmlDelegateModelItemMetaType>', which has
      no cute class yet.

    What to expect
    --------------

    - The C++ QQmlAdaptorModel::Accessors is created at the first use, not by
      'QQmlAdaptorModel::Accessors(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QQmlAdaptorModel::Accessors.
    - Each name of Qt's QQmlAdaptorModel::Accessors that has no cute function
      yet, 'createItem', holds a function that raises 'NotImplementedError',
      and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QByteArray = WAIT['QByteArray']
      QQmlAdaptorModel = WAIT['QQmlAdaptorModel']
      QQmlDelegateModelItem = WAIT['QQmlDelegateModelItem']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlAdaptorModel::Accessors'

    #  A C++ QQmlAdaptorModel::Accessors Python makes is of a Cute++ class,
    #  in which Python can take functions over. This ritual hands one over;
    #  see 'CuteMixin._takeOver'.
    __take_ritual__ = 'ritual_take_QQmlAdaptorModel_Accessors'

    #  The functions Qt calls itself that QQmlAdaptorModel::Accessors is the
    #  first to declare and that cannot be handed to Python yet, each as Qt
    #  declares it. A class of a program that writes one of them anew is
    #  refused, since Qt would never call what it wrote; see
    #  'CuteMixin._refuseLeftOut'.
    __virtual_left_out__ = {
        'rowCount': (
            'int QQmlAdaptorModel::Accessors::rowCount(const '
            'QQmlAdaptorModel &) const',
        ),
        'columnCount': (
            'int QQmlAdaptorModel::Accessors::columnCount(const '
            'QQmlAdaptorModel &) const',
        ),
        'value': (
            'QVariant QQmlAdaptorModel::Accessors::value(const '
            'QQmlAdaptorModel &, int, const QString &) const',
        ),
        'createItem': (
            'QQmlDelegateModelItem '
            '*QQmlAdaptorModel::Accessors::createItem(QQmlAdaptorModel &, '
            'const QQmlRefPointer<QQmlDelegateModelItemMetaType> &, int, '
            'int, int)',
        ),
        'notify': (
            'bool QQmlAdaptorModel::Accessors::notify(const '
            'QQmlAdaptorModel &, const QList<QQmlDelegateModelItem *> &, '
            'int, int, const QList<int> &) const',
        ),
        'parentModelIndex': (
            'QVariant QQmlAdaptorModel::Accessors::parentModelIndex(const '
            'QQmlAdaptorModel &) const',
        ),
        'modelIndex': (
            'QVariant QQmlAdaptorModel::Accessors::modelIndex(const '
            'QQmlAdaptorModel &, int) const',
        ),
        'canFetchMore': (
            'bool QQmlAdaptorModel::Accessors::canFetchMore(const '
            'QQmlAdaptorModel &) const',
        ),
    }

    #  The functions Qt calls itself that QQmlAdaptorModel::Accessors is the
    #  first to declare. A class of a program built on it can write one anew,
    #  and Qt then calls that. For each name: the key C++ knows the function
    #  by, what it gives, and what it takes.
    __virtual_functions__ = {
        'cleanup': (
            ('_ZNK16QQmlAdaptorModel9Accessors7cleanupERS_',
             ('nothing', 'nothing', ''),
             (
                 ('address', 'address', 'QtQmlModels:QQmlAdaptorModel'),
             )),
        ),
        'replaceWatchedRoles': (
            ('_ZNK16QQmlAdaptorModel9Accessors19replaceWatchedRolesERS_RK5Q'
             'ListI10QByteArrayES6_',
             ('nothing', 'nothing', ''),
             (
                 ('address', 'address', 'QtQmlModels:QQmlAdaptorModel'),
                 ('address', 'list', 'QList|QtCore:QByteArray'),
                 ('address', 'list', 'QList|QtCore:QByteArray'),
             )),
        ),
        'fetchMore': (
            ('_ZNK16QQmlAdaptorModel9Accessors9fetchMoreERS_',
             ('nothing', 'nothing', ''),
             (
                 ('address', 'address', 'QtQmlModels:QQmlAdaptorModel'),
             )),
        ),
    }

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlAdaptorModel::Accessors, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    propertyCache = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @propertyCache.GET
    def _getPropertyCache(self) -> QQmlPropertyCache.ConstPtr:
      """
      Reads Qt's data member 'QQmlPropertyCache::ConstPtr
      QQmlAdaptorModel::Accessors::propertyCache' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlAdaptorModel::Accessors. It keeps this object alive while it is
      held.
      """
      #  reads the data member QQmlPropertyCache::ConstPtr
      #      QQmlAdaptorModel::Accessors::propertyCache
      address = self._callAs(
          'QQmlAdaptorModel::Accessors',
          'ritual_get_16QQmlAdaptorModel9Accessors13propertyCache',
      )
      return QQmlPropertyCache.ConstPtr._cuteInside(address, self)

    @overload(QQmlAdaptorModel)
    def rowCount(self, parent: QQmlAdaptorModel) -> int:
      """
      Calls Qt's 'int QQmlAdaptorModel::Accessors::rowCount(const
      QQmlAdaptorModel &a0) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmladaptormodel-accessors.html#rowCount

      Parameters
      ----------

      parent : QQmlAdaptorModel
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  int QQmlAdaptorModel::Accessors::rowCount(const QQmlAdaptorModel
      #      &a0) const
      ritual = 'ritual_ZNK16QQmlAdaptorModel9Accessors8rowCountERKS_'
      if self.uglySide.isOurs():
        ritual = 'ritual_own_ZNK16QQmlAdaptorModel9Accessors8rowCountERKS_'
      return self._callAs(
          'QQmlAdaptorModel::Accessors', ritual, self._addressOf(parent),
      )

    @overload(QQmlAdaptorModel)
    def columnCount(self, parent: QQmlAdaptorModel) -> int:
      """
      Calls Qt's 'int QQmlAdaptorModel::Accessors::columnCount(const
      QQmlAdaptorModel &a0) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmladaptormodel-accessors.html#columnCount

      Parameters
      ----------

      parent : QQmlAdaptorModel
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  int QQmlAdaptorModel::Accessors::columnCount(const QQmlAdaptorModel
      #      &a0) const
      ritual = 'ritual_ZNK16QQmlAdaptorModel9Accessors11columnCountERKS_'
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZNK16QQmlAdaptorModel9Accessors11columnCountERKS_')
      return self._callAs(
          'QQmlAdaptorModel::Accessors', ritual, self._addressOf(parent),
      )

    @overload(QQmlAdaptorModel, int, str)
    def value(self, a0: QQmlAdaptorModel, a1: int, a2: str) -> QVariant:
      """
      Calls Qt's 'QVariant QQmlAdaptorModel::Accessors::value(const
      QQmlAdaptorModel &a0, int a1, const QString &a2) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmladaptormodel-accessors.html#value

      Parameters
      ----------

      a0 : QQmlAdaptorModel
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.

      a1 : int
        Passed on as it is.

      a2 : str
        Passed on as it is: a QString is made of it for the call.

      Returns
      -------

      QVariant
        A new cute QVariant around the copy Qt gave back. Python owns it.
      """
      #  QVariant QQmlAdaptorModel::Accessors::value(const QQmlAdaptorModel
      #      &a0, int a1, const QString &a2) const
      ritual = 'ritual_ZNK16QQmlAdaptorModel9Accessors5valueERKS_iRK7QString'
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZNK16QQmlAdaptorModel9Accessors5valueERKS_iRK7QStri'
            'ng')
      address = self._callAs(
          'QQmlAdaptorModel::Accessors', ritual, self._addressOf(a0), a1, a2,
      )
      from ..QtCore import QVariant
      return QVariant._cuteOwning(address)

    @overload(
        QQmlAdaptorModel, QList[QQmlDelegateModelItem], int, int, QList[int],
    )
    def notify(
        self,
        a0: QQmlAdaptorModel,
        a1: QList[QQmlDelegateModelItem],
        a2: int,
        a3: int,
        a4: QList[int],
    ) -> bool:
      """
      Calls Qt's 'bool QQmlAdaptorModel::Accessors::notify(const
      QQmlAdaptorModel &a0, const QList<QQmlDelegateModelItem *> &a1, int a2,
      int a3, const QList<int> &a4) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmladaptormodel-accessors.html#notify

      Parameters
      ----------

      a0 : QQmlAdaptorModel
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.

      a1 : QList[QQmlDelegateModelItem]
        Passed on as a list of Qt: Qt reads the C++ list, which stays
        Python's own. A list or tuple of Python is made into one first, and
        refused when an element does not fit.

      a2 : int
        Passed on as it is.

      a3 : int
        Passed on as it is.

      a4 : QList[int]
        Passed on as a list of Qt: Qt reads the C++ list, which stays
        Python's own. A list or tuple of Python is made into one first, and
        refused when an element does not fit.
      """
      #  bool QQmlAdaptorModel::Accessors::notify(const QQmlAdaptorModel &a0,
      #      const QList<QQmlDelegateModelItem *> &a1, int a2, int a3, const
      #      QList<int> &a4) const
      ritual = (
          'ritual_ZNK16QQmlAdaptorModel9Accessors6notifyERKS_RK5QListIP21QQ'
          'mlDelegateModelItemEiiRKS3_IiE')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZNK16QQmlAdaptorModel9Accessors6notifyERKS_RK5QList'
            'IP21QQmlDelegateModelItemEiiRKS3_IiE')
      return self._callAs(
          'QQmlAdaptorModel::Accessors', ritual,
          self._addressOf(a0), self._valueOf(a1), a2, a3, self._valueOf(a4),
      )

    @overload(QQmlAdaptorModel)
    def parentModelIndex(self, a0: QQmlAdaptorModel) -> QVariant:
      """
      Calls Qt's 'QVariant
      QQmlAdaptorModel::Accessors::parentModelIndex(const QQmlAdaptorModel
      &a0) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmladaptormodel-accessors.html#parentModelIndex

      Parameters
      ----------

      a0 : QQmlAdaptorModel
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.

      Returns
      -------

      QVariant
        A new cute QVariant around the copy Qt gave back. Python owns it.
      """
      #  QVariant QQmlAdaptorModel::Accessors::parentModelIndex(const
      #      QQmlAdaptorModel &a0) const
      ritual = (
          'ritual_ZNK16QQmlAdaptorModel9Accessors16parentModelIndexERKS_')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZNK16QQmlAdaptorModel9Accessors16parentModelIndexER'
            'KS_')
      address = self._callAs(
          'QQmlAdaptorModel::Accessors', ritual, self._addressOf(a0),
      )
      from ..QtCore import QVariant
      return QVariant._cuteOwning(address)

    @overload(QQmlAdaptorModel, int)
    def modelIndex(self, a0: QQmlAdaptorModel, a1: int) -> QVariant:
      """
      Calls Qt's 'QVariant QQmlAdaptorModel::Accessors::modelIndex(const
      QQmlAdaptorModel &a0, int a1) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmladaptormodel-accessors.html#modelIndex

      Parameters
      ----------

      a0 : QQmlAdaptorModel
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.

      a1 : int
        Passed on as it is.

      Returns
      -------

      QVariant
        A new cute QVariant around the copy Qt gave back. Python owns it.
      """
      #  QVariant QQmlAdaptorModel::Accessors::modelIndex(const
      #      QQmlAdaptorModel &a0, int a1) const
      ritual = 'ritual_ZNK16QQmlAdaptorModel9Accessors10modelIndexERKS_i'
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZNK16QQmlAdaptorModel9Accessors10modelIndexERKS_i')
      address = self._callAs(
          'QQmlAdaptorModel::Accessors', ritual, self._addressOf(a0), a1,
      )
      from ..QtCore import QVariant
      return QVariant._cuteOwning(address)

    @overload(QQmlAdaptorModel)
    def canFetchMore(self, a0: QQmlAdaptorModel) -> bool:
      """
      Calls Qt's 'bool QQmlAdaptorModel::Accessors::canFetchMore(const
      QQmlAdaptorModel &a0) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmladaptormodel-accessors.html#canFetchMore

      Parameters
      ----------

      a0 : QQmlAdaptorModel
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  bool QQmlAdaptorModel::Accessors::canFetchMore(const
      #      QQmlAdaptorModel &a0) const
      ritual = 'ritual_ZNK16QQmlAdaptorModel9Accessors12canFetchMoreERKS_'
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZNK16QQmlAdaptorModel9Accessors12canFetchMoreERKS_')
      return self._callAs(
          'QQmlAdaptorModel::Accessors', ritual, self._addressOf(a0),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @propertyCache.SET
    def _setPropertyCache(self, value: QQmlPropertyCache.ConstPtr) -> None:
      """
      Writes Qt's data member 'QQmlPropertyCache::ConstPtr
      QQmlAdaptorModel::Accessors::propertyCache'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlPropertyCache.ConstPtr):
        raise TypeException(
            'propertyCache', value, QQmlPropertyCache.ConstPtr)
      #  writes the data member QQmlPropertyCache::ConstPtr
      #      QQmlAdaptorModel::Accessors::propertyCache
      self._callAs(
          'QQmlAdaptorModel::Accessors',
          'ritual_set_16QQmlAdaptorModel9Accessors13propertyCache',
          self._valueOf(value),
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

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlAdaptorModel::Accessors::Accessors()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmladaptormodel-accessors.html#Accessors
      """
      #  QQmlAdaptorModel::Accessors::Accessors()
      self._noteCreation(
          QQmlAdaptorModel.Accessors, lambda: Rituals.callFrom(
              'QtQmlModels', 'ritual_ZN16QQmlAdaptorModel9AccessorsC1Ev'))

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

    @overload(QQmlAdaptorModel)
    def cleanup(self, a0: QQmlAdaptorModel) -> None:
      """
      Calls Qt's 'void QQmlAdaptorModel::Accessors::cleanup(QQmlAdaptorModel
      &a0) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmladaptormodel-accessors.html#cleanup

      Parameters
      ----------

      a0 : QQmlAdaptorModel
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  void QQmlAdaptorModel::Accessors::cleanup(QQmlAdaptorModel &a0)
      #      const
      ritual = 'ritual_ZNK16QQmlAdaptorModel9Accessors7cleanupERS_'
      if self.uglySide.isOurs():
        ritual = 'ritual_own_ZNK16QQmlAdaptorModel9Accessors7cleanupERS_'
      self._callAs(
          'QQmlAdaptorModel::Accessors', ritual, self._addressOf(a0),
      )

    @overload(QQmlAdaptorModel, QList[QByteArray], QList[QByteArray])
    def replaceWatchedRoles(
        self,
        a0: QQmlAdaptorModel,
        a1: QList[QByteArray],
        a2: QList[QByteArray],
    ) -> None:
      """
      Calls Qt's 'void
      QQmlAdaptorModel::Accessors::replaceWatchedRoles(QQmlAdaptorModel &a0,
      const QList<QByteArray> &a1, const QList<QByteArray> &a2) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmladaptormodel-accessors.html

      Parameters
      ----------

      a0 : QQmlAdaptorModel
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.

      a1 : QList[QByteArray]
        Passed on as a list of Qt: Qt reads the C++ list, which stays
        Python's own. A list or tuple of Python is made into one first, and
        refused when an element does not fit.

      a2 : QList[QByteArray]
        Passed on as a list of Qt: Qt reads the C++ list, which stays
        Python's own. A list or tuple of Python is made into one first, and
        refused when an element does not fit.
      """
      #  void QQmlAdaptorModel::Accessors::replaceWatchedRoles(
      #      QQmlAdaptorModel &a0, const QList<QByteArray> &a1, const
      #      QList<QByteArray> &a2) const
      ritual = (
          'ritual_ZNK16QQmlAdaptorModel9Accessors19replaceWatchedRolesERS_R'
          'K5QListI10QByteArrayES6_')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZNK16QQmlAdaptorModel9Accessors19replaceWatchedRole'
            'sERS_RK5QListI10QByteArrayES6_')
      self._callAs(
          'QQmlAdaptorModel::Accessors', ritual,
          self._addressOf(a0), self._valueOf(a1), self._valueOf(a2),
      )

    @overload(QQmlAdaptorModel)
    def fetchMore(self, a0: QQmlAdaptorModel) -> None:
      """
      Calls Qt's 'void
      QQmlAdaptorModel::Accessors::fetchMore(QQmlAdaptorModel &a0) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmladaptormodel-accessors.html#fetchMore

      Parameters
      ----------

      a0 : QQmlAdaptorModel
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  void QQmlAdaptorModel::Accessors::fetchMore(QQmlAdaptorModel &a0)
      #      const
      ritual = 'ritual_ZNK16QQmlAdaptorModel9Accessors9fetchMoreERS_'
      if self.uglySide.isOurs():
        ritual = 'ritual_own_ZNK16QQmlAdaptorModel9Accessors9fetchMoreERS_'
      self._callAs(
          'QQmlAdaptorModel::Accessors', ritual, self._addressOf(a0),
      )

    @staticmethod
    def createItem(*__, **_) -> Never:
      """
      Qt's 'QQmlDelegateModelItem
      *QQmlAdaptorModel::Accessors::createItem(QQmlAdaptorModel &a0, const
      QQmlRefPointer<QQmlDelegateModelItemMetaType> &a1, int a2, int a3, int
      a4)': names 'QQmlRefPointer<QQmlDelegateModelItemMetaType>', which has
      no cute class yet.
      """
      raise NotImplementedError(
          "'QQmlAdaptorModel.Accessors.createItem' has no cute function "
          "yet. Qt's 'QQmlDelegateModelItem "
          "*QQmlAdaptorModel::Accessors::createItem(QQmlAdaptorModel &a0, "
          "const QQmlRefPointer<QQmlDelegateModelItemMetaType> &a1, int a2, "
          "int a3, int a4)': names "
          "'QQmlRefPointer<QQmlDelegateModelItemMetaType>', which has no "
          "cute class yet.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlGuardImpl)
  @overload(NoneType)
  def objectDestroyedImpl(guard: Optional[QQmlGuardImpl]) -> None:
    """
    Calls Qt's 'void QQmlAdaptorModel::objectDestroyedImpl(QQmlGuardImpl
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmladaptormodel.html#objectDestroyedImpl

    Parameters
    ----------

    guard : Optional[QQmlGuardImpl]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlAdaptorModel::objectDestroyedImpl(QQmlGuardImpl *a0)
    Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN16QQmlAdaptorModel19objectDestroyedImplEP13QQmlGuardImpl',
        CuteMixin._addressOf(guard))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlAdaptorModel'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlAdaptorModel, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  accessors = Field()
  rootIndex = Field()
  list = Field()
  modelStrongReference = Field()
  modelItemRevision = Field()
  delegateModelAccess = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @accessors.GET
  def _getAccessors(self) -> Optional[Accessors]:
    """
    Reads Qt's data member 'QQmlAdaptorModel::Accessors *
    QQmlAdaptorModel::accessors'.
    """
    #  reads the data member Accessors * QQmlAdaptorModel::accessors
    address = self.uglySide.call('ritual_get_16QQmlAdaptorModel9accessors')
    return QQmlAdaptorModel.Accessors._cuteAt(address)

  @rootIndex.GET
  def _getRootIndex(self) -> QPersistentModelIndex:
    """
    Reads Qt's data member 'QPersistentModelIndex
    QQmlAdaptorModel::rootIndex' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlAdaptorModel. It keeps this object alive while it is held.
    """
    #  reads the data member QPersistentModelIndex
    #      QQmlAdaptorModel::rootIndex
    address = self.uglySide.call('ritual_get_16QQmlAdaptorModel9rootIndex')
    from ..QtCore import QPersistentModelIndex
    return QPersistentModelIndex._cuteInside(address, self)

  @list.GET
  def _getList(self) -> QQmlListAccessor:
    """
    Reads Qt's data member 'QQmlListAccessor QQmlAdaptorModel::list' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlAdaptorModel. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQmlListAccessor QQmlAdaptorModel::list
    address = self.uglySide.call('ritual_get_16QQmlAdaptorModel4list')
    from . import QQmlListAccessor
    return QQmlListAccessor._cuteInside(address, self)

  @modelStrongReference.GET
  def _getModelStrongReference(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    QQmlAdaptorModel::modelStrongReference' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlAdaptorModel. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::PersistentValue
    #      QQmlAdaptorModel::modelStrongReference
    address = self.uglySide.call(
        'ritual_get_16QQmlAdaptorModel20modelStrongReference',
    )
    return QV4.PersistentValue._cuteInside(address, self)

  @modelItemRevision.GET
  def _getModelItemRevision(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision
    QQmlAdaptorModel::modelItemRevision' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlAdaptorModel. It keeps this object alive while it is held.
    """
    #  reads the data member QTypeRevision
    #      QQmlAdaptorModel::modelItemRevision
    address = self.uglySide.call(
        'ritual_get_16QQmlAdaptorModel17modelItemRevision',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @delegateModelAccess.GET
  def _getDelegateModelAccess(self) -> QQmlDelegateModel.DelegateModelAccess:
    """
    Reads Qt's data member 'QQmlDelegateModel::DelegateModelAccess
    QQmlAdaptorModel::delegateModelAccess'.
    """
    #  reads the data member QQmlDelegateModel::DelegateModelAccess
    #      QQmlAdaptorModel::delegateModelAccess
    return QQmlDelegateModel.DelegateModelAccess(self.uglySide.call(
        'ritual_get_16QQmlAdaptorModel19delegateModelAccess',
    ))

  def model(self) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlAdaptorModel::model() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#model

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlAdaptorModel::model() const
    address = self.uglySide.call('ritual_ZNK16QQmlAdaptorModel5modelEv')
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQmlAdaptorModel::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#isValid
    """
    #  bool QQmlAdaptorModel::isValid() const
    return self.uglySide.call('ritual_ZNK16QQmlAdaptorModel7isValidEv')

  def count(self) -> int:
    """
    Calls Qt's 'int QQmlAdaptorModel::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#count
    """
    #  int QQmlAdaptorModel::count() const
    return self.uglySide.call('ritual_ZNK16QQmlAdaptorModel5countEv')

  def rowCount(self) -> int:
    """
    Calls Qt's 'int QQmlAdaptorModel::rowCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#rowCount
    """
    #  int QQmlAdaptorModel::rowCount() const
    return self.uglySide.call('ritual_ZNK16QQmlAdaptorModel8rowCountEv')

  def columnCount(self) -> int:
    """
    Calls Qt's 'int QQmlAdaptorModel::columnCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#columnCount
    """
    #  int QQmlAdaptorModel::columnCount() const
    return self.uglySide.call('ritual_ZNK16QQmlAdaptorModel11columnCountEv')

  @overload(int)
  def rowAt(self, index: int) -> int:
    """
    Calls Qt's 'int QQmlAdaptorModel::rowAt(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#rowAt

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QQmlAdaptorModel::rowAt(int index) const
    return self.uglySide.call('ritual_ZNK16QQmlAdaptorModel5rowAtEi', index)

  @overload(int)
  def columnAt(self, index: int) -> int:
    """
    Calls Qt's 'int QQmlAdaptorModel::columnAt(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#columnAt

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QQmlAdaptorModel::columnAt(int index) const
    return self.uglySide.call(
        'ritual_ZNK16QQmlAdaptorModel8columnAtEi', index,
    )

  @overload(int, int)
  def indexAt(self, row: int, column: int) -> int:
    """
    Calls Qt's 'int QQmlAdaptorModel::indexAt(int row, int column) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#indexAt

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.
    """
    #  int QQmlAdaptorModel::indexAt(int row, int column) const
    return self.uglySide.call(
        'ritual_ZNK16QQmlAdaptorModel7indexAtEii', row, column,
    )

  def adaptsAim(self) -> bool:
    """
    Calls Qt's 'bool QQmlAdaptorModel::adaptsAim() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#adaptsAim
    """
    #  bool QQmlAdaptorModel::adaptsAim() const
    return self.uglySide.call('ritual_ZNK16QQmlAdaptorModel9adaptsAimEv')

  @overload(int, str)
  def value(self, index: int, role: str) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlAdaptorModel::value(int index, const QString
    &role) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#value

    Parameters
    ----------

    index : int
      Passed on as it is.

    role : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlAdaptorModel::value(int index, const QString &role) const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlAdaptorModel5valueEiRK7QString', index, role,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def hasProxyObject(self) -> bool:
    """
    Calls Qt's 'bool QQmlAdaptorModel::hasProxyObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmladaptormodel.html#hasProxyObject
    """
    #  bool QQmlAdaptorModel::hasProxyObject() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlAdaptorModel14hasProxyObjectEv',
    )

  @overload(QList[QQmlDelegateModelItem], int, int, QList[int])
  def notify(
      self,
      items: QList[QQmlDelegateModelItem],
      index: int,
      count: int,
      roles: QList[int],
  ) -> bool:
    """
    Calls Qt's 'bool QQmlAdaptorModel::notify(const
    QList<QQmlDelegateModelItem *> &items, int index, int count, const
    QList<int> &roles) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#notify

    Parameters
    ----------

    items : QList[QQmlDelegateModelItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    index : int
      Passed on as it is.

    count : int
      Passed on as it is.

    roles : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  bool QQmlAdaptorModel::notify(const QList<QQmlDelegateModelItem *>
    #      &items, int index, int count, const QList<int> &roles) const
    return self.uglySide.call(
        'ritual_ZNK16QQmlAdaptorModel6notifyERK5QListIP21QQmlDelegateModelI'
        'temEiiRKS0_IiE',
        self._valueOf(items), index, count, self._valueOf(roles),
    )

  @overload(int)
  def modelIndex(self, index: int) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlAdaptorModel::modelIndex(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#modelIndex

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlAdaptorModel::modelIndex(int index) const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlAdaptorModel10modelIndexEi', index,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def parentModelIndex(self) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlAdaptorModel::parentModelIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmladaptormodel.html#parentModelIndex

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlAdaptorModel::parentModelIndex() const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlAdaptorModel16parentModelIndexEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def canFetchMore(self) -> bool:
    """
    Calls Qt's 'bool QQmlAdaptorModel::canFetchMore() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#canFetchMore
    """
    #  bool QQmlAdaptorModel::canFetchMore() const
    return self.uglySide.call('ritual_ZNK16QQmlAdaptorModel12canFetchMoreEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @accessors.SET
  def _setAccessors(self, value: Accessors) -> None:
    """
    Writes Qt's data member 'QQmlAdaptorModel::Accessors *
    QQmlAdaptorModel::accessors'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlAdaptorModel.Accessors, NoneType)):
      raise TypeException(
          'accessors', value, QQmlAdaptorModel.Accessors, NoneType)
    #  writes the data member Accessors * QQmlAdaptorModel::accessors
    self.uglySide.call(
        'ritual_set_16QQmlAdaptorModel9accessors',
        self._addressOf(value, 'QQmlAdaptorModel::Accessors'),
    )

  @rootIndex.SET
  def _setRootIndex(self, value: QPersistentModelIndex) -> None:
    """
    Writes Qt's data member 'QPersistentModelIndex
    QQmlAdaptorModel::rootIndex'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QPersistentModelIndex
    if not isinstance(value, QPersistentModelIndex):
      raise TypeException('rootIndex', value, QPersistentModelIndex)
    #  writes the data member QPersistentModelIndex
    #      QQmlAdaptorModel::rootIndex
    self.uglySide.call(
        'ritual_set_16QQmlAdaptorModel9rootIndex', self._valueOf(value),
    )

  @list.SET
  def _setList(self, value: QQmlListAccessor) -> None:
    """
    Writes Qt's data member 'QQmlListAccessor QQmlAdaptorModel::list'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlListAccessor
    if not isinstance(value, QQmlListAccessor):
      raise TypeException('list', value, QQmlListAccessor)
    #  writes the data member QQmlListAccessor QQmlAdaptorModel::list
    self.uglySide.call(
        'ritual_set_16QQmlAdaptorModel4list', self._valueOf(value),
    )

  @modelStrongReference.SET
  def _setModelStrongReference(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    QQmlAdaptorModel::modelStrongReference'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException('modelStrongReference', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      QQmlAdaptorModel::modelStrongReference
    self.uglySide.call(
        'ritual_set_16QQmlAdaptorModel20modelStrongReference',
        self._valueOf(value),
    )

  @modelItemRevision.SET
  def _setModelItemRevision(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlAdaptorModel::modelItemRevision'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('modelItemRevision', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlAdaptorModel::modelItemRevision
    self.uglySide.call(
        'ritual_set_16QQmlAdaptorModel17modelItemRevision',
        self._valueOf(value),
    )

  @delegateModelAccess.SET
  def _setDelegateModelAccess(
      self,
      value: QQmlDelegateModel.DelegateModelAccess,
  ) -> None:
    """
    Writes Qt's data member 'QQmlDelegateModel::DelegateModelAccess
    QQmlAdaptorModel::delegateModelAccess'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlDelegateModel.DelegateModelAccess):
      raise TypeException(
          'delegateModelAccess', value, QQmlDelegateModel.DelegateModelAccess)
    #  writes the data member QQmlDelegateModel::DelegateModelAccess
    #      QQmlAdaptorModel::delegateModelAccess
    self.uglySide.call(
        'ritual_set_16QQmlAdaptorModel19delegateModelAccess', value.value,
    )

  @overload(QVariant)
  def setModel(self, variant: QVariant) -> None:
    """
    Calls Qt's 'void QQmlAdaptorModel::setModel(const QVariant &variant)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#setModel

    Parameters
    ----------

    variant : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQmlAdaptorModel::setModel(const QVariant &variant)
    self.uglySide.call(
        'ritual_ZN16QQmlAdaptorModel8setModelERK8QVariant',
        self._valueOf(variant),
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
    Notes what was given, for Qt's 'QQmlAdaptorModel::QQmlAdaptorModel()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmladaptormodel.html#QQmlAdaptorModel
    """
    #  QQmlAdaptorModel::QQmlAdaptorModel()
    self._noteCreation(QQmlAdaptorModel, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN16QQmlAdaptorModelC1Ev'))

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

  def invalidateModel(self) -> None:
    """
    Calls Qt's 'void QQmlAdaptorModel::invalidateModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmladaptormodel.html#invalidateModel
    """
    #  void QQmlAdaptorModel::invalidateModel()
    self.uglySide.call('ritual_ZN16QQmlAdaptorModel15invalidateModelEv')

  @overload(QTypeRevision)
  def useImportVersion(self, revision: QTypeRevision) -> None:
    """
    Calls Qt's 'void QQmlAdaptorModel::useImportVersion(QTypeRevision
    revision)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmladaptormodel.html#useImportVersion

    Parameters
    ----------

    revision : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.
    """
    #  void QQmlAdaptorModel::useImportVersion(QTypeRevision revision)
    self.uglySide.call(
        'ritual_ZN16QQmlAdaptorModel16useImportVersionE13QTypeRevision',
        self._valueOf(revision),
    )

  def aim(self) -> Optional[QAbstractItemModel]:
    """
    Calls Qt's 'QAbstractItemModel *QQmlAdaptorModel::aim()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#aim

    Returns
    -------

    Optional[QAbstractItemModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractItemModel *QQmlAdaptorModel::aim()
    address = self.uglySide.call('ritual_ZN16QQmlAdaptorModel3aimEv')
    from ..QtCore import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  @overload(QList[QByteArray], QList[QByteArray])
  def replaceWatchedRoles(
      self,
      oldRoles: QList[QByteArray],
      newRoles: QList[QByteArray],
  ) -> None:
    """
    Calls Qt's 'void QQmlAdaptorModel::replaceWatchedRoles(const
    QList<QByteArray> &oldRoles, const QList<QByteArray> &newRoles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmladaptormodel.html#replaceWatchedRoles

    Parameters
    ----------

    oldRoles : QList[QByteArray]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    newRoles : QList[QByteArray]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlAdaptorModel::replaceWatchedRoles(const QList<QByteArray>
    #      &oldRoles, const QList<QByteArray> &newRoles)
    self.uglySide.call(
        'ritual_ZN16QQmlAdaptorModel19replaceWatchedRolesERK5QListI10QByteA'
        'rrayES4_',
        self._valueOf(oldRoles), self._valueOf(newRoles),
    )

  def fetchMore(self) -> None:
    """
    Calls Qt's 'void QQmlAdaptorModel::fetchMore()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmladaptormodel.html#fetchMore
    """
    #  void QQmlAdaptorModel::fetchMore()
    self.uglySide.call('ritual_ZN16QQmlAdaptorModel9fetchMoreEv')

  @staticmethod
  def createItem(*__, **_) -> Never:
    """
    Qt's 'QQmlDelegateModelItem *QQmlAdaptorModel::createItem(const
    QQmlRefPointer<QQmlDelegateModelItemMetaType> &metaType, int index)':
    names 'QQmlRefPointer<QQmlDelegateModelItemMetaType>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlAdaptorModel.createItem' has no cute function yet. Qt's "
        "'QQmlDelegateModelItem *QQmlAdaptorModel::createItem(const "
        "QQmlRefPointer<QQmlDelegateModelItemMetaType> &metaType, int "
        "index)': names 'QQmlRefPointer<QQmlDelegateModelItemMetaType>', "
        "which has no cute class yet.")
