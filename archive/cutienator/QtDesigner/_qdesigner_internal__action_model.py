"""
qdesigner_internal::ActionModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/actionrepository_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::ActionModel to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QStringList
from ..QtGui import QStandardItemModel
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QMimeData, QModelIndex
  from ..QtGui import QAction, QIcon, QStandardItem
  from ..QtWidgets import QWidget
  from . import QDesignerFormEditorInterface, QDesignerPropertySheetExtension
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAction = WAIT['QAction']
  QDesignerFormEditorInterface = WAIT['QDesignerFormEditorInterface']
  QDesignerPropertySheetExtension = WAIT['QDesignerPropertySheetExtension']
  QIcon = WAIT['QIcon']
  QMimeData = WAIT['QMimeData']
  QModelIndex = WAIT['QModelIndex']
  QStandardItem = WAIT['QStandardItem']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ActionModel(QStandardItemModel):
  """
  The cute side of Qt's qdesigner_internal::ActionModel: a plain Python
  object standing in front of one C++ qdesigner_internal::ActionModel.

  It is built on the cute 'QStandardItemModel', as Qt's
  qdesigner_internal::ActionModel is built on Qt's QStandardItemModel, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::ActionModel that has a ritual
  and that Python can call so far, 18 names in all: 'metaObject', 'tr',
  'initialize', 'clearActions', 'addAction', 'remove', 'update',
  'findAction', 'actionName', 'actionAt', 'indexOf', 'mimeData', 'mimeTypes',
  'dropMimeData', 'associatedWidgets', 'actionShortCut',
  'resourceImageDropped', 'setItems'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's qdesigner_internal::ActionModel
  that Python can read are attributes, 2 in all: 'm_emptyIcon', 'm_core'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *qdesigner_internal::ActionModel::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int qdesigner_internal::ActionModel::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  3 of the 25 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ qdesigner_internal::ActionModel is created at the first use, not
    by 'qdesigner_internal::ActionModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::ActionModel.
  - Qt tells when it has removed the C++ qdesigner_internal::ActionModel.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside qdesigner_internal::ActionModel, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class Columns(CuteNum):
    """
    The enum 'qdesigner_internal::ActionModel::Columns' of Qt, with the 8
    names Qt gives in it.
    """

    NameColumn = Kee[int](0)
    UsedColumn = Kee[int](1)
    TextColumn = Kee[int](2)
    ShortCutColumn = Kee[int](3)
    CheckedColumn = Kee[int](4)
    ToolTipColumn = Kee[int](5)
    MenuRoleColumn = Kee[int](6)
    NumColumns = Kee[int](7)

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
    Calls Qt's 'QString qdesigner_internal::ActionModel::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#tr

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
    #  QString qdesigner_internal::ActionModel::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal11ActionModel2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QAction)
  @overload(NoneType)
  def associatedWidgets(action: Optional[QAction]) -> QList[QWidget]:
    """
    Calls Qt's 'QWidgetList
    qdesigner_internal::ActionModel::associatedWidgets(const QAction
    *action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QWidget]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QWidgetList qdesigner_internal::ActionModel::associatedWidgets(const
    #      QAction *action)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal11ActionModel17associatedWidgetsEPK7Q'
        'Action',
        CuteMixin._addressOf(action),
    )
    from ..QtWidgets import QWidget
    return QList[QWidget]._cuteOwning(address)

  @staticmethod
  @overload(QDesignerFormEditorInterface, QAction)
  @overload(QDesignerFormEditorInterface, NoneType)
  @overload(NoneType, QAction)
  @overload(NoneType, NoneType)
  def actionShortCut(
      core: Optional[QDesignerFormEditorInterface],
      action: Optional[QAction],
  ) -> qdesigner_internal.PropertySheetKeySequenceValue:
    """
    Calls Qt's 'PropertySheetKeySequenceValue
    qdesigner_internal::ActionModel::actionShortCut(
    QDesignerFormEditorInterface *core, QAction *action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#actionShortCut

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    qdesigner_internal.PropertySheetKeySequenceValue
      A new cute qdesigner_internal::PropertySheetKeySequenceValue around the
      copy Qt gave back. Python owns it.
    """
    #  PropertySheetKeySequenceValue
    #      qdesigner_internal::ActionModel::actionShortCut(
    #      QDesignerFormEditorInterface *core, QAction *action)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal11ActionModel14actionShortCutEP28QDes'
        'ignerFormEditorInterfaceP7QAction',
        CuteMixin._addressOf(core), CuteMixin._addressOf(action),
    )
    return qdesigner_internal.PropertySheetKeySequenceValue._cuteOwning(address)

  @staticmethod
  @overload(QDesignerPropertySheetExtension)
  @overload(NoneType)
  def actionShortCut(
      ps: Optional[QDesignerPropertySheetExtension],
  ) -> qdesigner_internal.PropertySheetKeySequenceValue:
    """
    Calls Qt's 'PropertySheetKeySequenceValue
    qdesigner_internal::ActionModel::actionShortCut(const
    QDesignerPropertySheetExtension *ps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#actionShortCut

    Parameters
    ----------

    ps : Optional[QDesignerPropertySheetExtension]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    qdesigner_internal.PropertySheetKeySequenceValue
      A new cute qdesigner_internal::PropertySheetKeySequenceValue around the
      copy Qt gave back. Python owns it.
    """
    #  PropertySheetKeySequenceValue
    #      qdesigner_internal::ActionModel::actionShortCut(const
    #      QDesignerPropertySheetExtension *ps)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal11ActionModel14actionShortCutEPK31QDe'
        'signerPropertySheetExtension',
        CuteMixin._addressOf(ps, 'QDesignerPropertySheetExtension'),
    )
    return qdesigner_internal.PropertySheetKeySequenceValue._cuteOwning(address)

  @staticmethod
  @overload(
      QDesignerFormEditorInterface, QAction, QIcon, QList[QStandardItem],
  )
  @overload(
      QDesignerFormEditorInterface, NoneType, QIcon, QList[QStandardItem],
  )
  @overload(NoneType, QAction, QIcon, QList[QStandardItem])
  @overload(NoneType, NoneType, QIcon, QList[QStandardItem])
  def setItems(
      core: Optional[QDesignerFormEditorInterface],
      a: Optional[QAction],
      defaultIcon: QIcon,
      sl: QList[QStandardItem],
  ) -> QList[QStandardItem]:
    """
    Calls Qt's 'void
    qdesigner_internal::ActionModel::setItems(QDesignerFormEditorInterface
    *core, QAction *a, const QIcon &defaultIcon, QStandardItemList &sl)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#setItems

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    defaultIcon : QIcon
      Passed on as a value: Qt reads the C++ QIcon, which stays Python's own.

    sl : QList[QStandardItem]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QList[QStandardItem]
      What Qt left in 'sl', in that order.
    """
    #  void qdesigner_internal::ActionModel::setItems(
    #      QDesignerFormEditorInterface *core, QAction *a, const QIcon
    #      &defaultIcon, QStandardItemList &sl)
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal11ActionModel8setItemsEP28QDesignerFo'
        'rmEditorInterfaceP7QActionRK5QIconR5QListIP13QStandardItemE',
        CuteMixin._addressOf(core), CuteMixin._addressOf(a),
        CuteMixin._valueOf(defaultIcon), CuteMixin._valueOf(sl),
    )
    return sl

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::ActionModel'
  #  The signals Qt declares in qdesigner_internal::ActionModel, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('resourceImageDropped',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::ActionModel, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_emptyIcon = Field()
  m_core = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_emptyIcon.GET
  def _getM_emptyIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon
    qdesigner_internal::ActionModel::m_emptyIcon'.
    """
    #  reads the data member const QIcon
    #      qdesigner_internal::ActionModel::m_emptyIcon
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal11ActionModel11m_emptyIcon',
    )
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  @m_core.GET
  def _getM_core(self) -> Optional[QDesignerFormEditorInterface]:
    """
    Reads Qt's data member 'QDesignerFormEditorInterface *
    qdesigner_internal::ActionModel::m_core'.
    """
    #  reads the data member QDesignerFormEditorInterface *
    #      qdesigner_internal::ActionModel::m_core
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal11ActionModel6m_core',
    )
    from . import QDesignerFormEditorInterface
    return QDesignerFormEditorInterface._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *qdesigner_internal::ActionModel::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *qdesigner_internal::ActionModel::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal11ActionModel10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QAction)
  @overload(NoneType)
  def findAction(self, action: Optional[QAction]) -> int:
    """
    Calls Qt's 'int qdesigner_internal::ActionModel::findAction(QAction *a0)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#findAction

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int qdesigner_internal::ActionModel::findAction(QAction *a0) const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal11ActionModel10findActionEP7QAction',
        self._addressOf(action),
    )

  @overload(int)
  def actionName(self, row: int) -> str:
    """
    Calls Qt's 'QString qdesigner_internal::ActionModel::actionName(int row)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#actionName

    Parameters
    ----------

    row : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString qdesigner_internal::ActionModel::actionName(int row) const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal11ActionModel10actionNameEi', row,
    )

  @overload(QModelIndex)
  def actionAt(self, index: QModelIndex) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *qdesigner_internal::ActionModel::actionAt(const
    QModelIndex &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#actionAt

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *qdesigner_internal::ActionModel::actionAt(const QModelIndex
    #      &index) const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal11ActionModel8actionAtERK11QModelInd'
        'ex',
        self._valueOf(index),
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @overload(QAction)
  @overload(NoneType)
  def indexOf(self, a: Optional[QAction]) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex qdesigner_internal::ActionModel::indexOf(QAction
    *a) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#indexOf

    Parameters
    ----------

    a : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex qdesigner_internal::ActionModel::indexOf(QAction *a) const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal11ActionModel7indexOfEP7QAction',
        self._addressOf(a),
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QList[QModelIndex])
  def mimeData(self, indexes: QList[QModelIndex]) -> Optional[QMimeData]:
    """
    Calls Qt's 'QMimeData *qdesigner_internal::ActionModel::mimeData(const
    QModelIndexList &indexes) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#mimeData

    Parameters
    ----------

    indexes : QList[QModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QMimeData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMimeData *qdesigner_internal::ActionModel::mimeData(const
    #      QModelIndexList &indexes) const
    ritual = (
        'ritual_ZNK18qdesigner_internal11ActionModel8mimeDataERK5QListI11QM'
        'odelIndexE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18qdesigner_internal11ActionModel8mimeDataERK5QLis'
          'tI11QModelIndexE')
    address = self.uglySide.call(ritual, self._valueOf(indexes))
    from ..QtCore import QMimeData
    return QMimeData._cuteAt(address)

  def mimeTypes(self) -> QStringList:
    """
    Calls Qt's 'QStringList qdesigner_internal::ActionModel::mimeTypes()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#mimeTypes

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList qdesigner_internal::ActionModel::mimeTypes() const
    ritual = 'ritual_ZNK18qdesigner_internal11ActionModel9mimeTypesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18qdesigner_internal11ActionModel9mimeTypesEv'
    address = self.uglySide.call(ritual)
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_core.SET
  def _setM_core(self, value: QDesignerFormEditorInterface) -> None:
    """
    Writes Qt's data member 'QDesignerFormEditorInterface *
    qdesigner_internal::ActionModel::m_core'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QDesignerFormEditorInterface
    if not isinstance(value, (QDesignerFormEditorInterface, NoneType)):
      raise TypeException(
          'm_core', value, QDesignerFormEditorInterface, NoneType)
    #  writes the data member QDesignerFormEditorInterface *
    #      qdesigner_internal::ActionModel::m_core
    self.uglySide.call(
        'ritual_set_18qdesigner_internal11ActionModel6m_core',
        self._addressOf(value),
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
  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::ActionModel::ActionModel(QWidget *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#ActionModel

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  qdesigner_internal::ActionModel::ActionModel(QWidget *parent)
    self._noteCreation(ActionModel, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal11ActionModelC1EP7QWidget',
        self._addressOf(parent),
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

  @overload(QDesignerFormEditorInterface)
  @overload(NoneType)
  def initialize(self, core: Optional[QDesignerFormEditorInterface]) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ActionModel::initialize(QDesignerFormEditorInterface
    *core)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#initialize

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ActionModel::initialize(
    #      QDesignerFormEditorInterface *core)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal11ActionModel10initializeEP28QDesigne'
        'rFormEditorInterface',
        self._addressOf(core),
    )

  def clearActions(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionModel::clearActions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#clearActions
    """
    #  void qdesigner_internal::ActionModel::clearActions()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal11ActionModel12clearActionsEv',
    )

  @overload(QAction)
  @overload(NoneType)
  def addAction(self, a: Optional[QAction]) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex
    qdesigner_internal::ActionModel::addAction(QAction *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#addAction

    Parameters
    ----------

    a : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex qdesigner_internal::ActionModel::addAction(QAction *a)
    address = self.uglySide.call(
        'ritual_ZN18qdesigner_internal11ActionModel9addActionEP7QAction',
        self._addressOf(a),
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int)
  def remove(self, row: int) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionModel::remove(int row)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#remove

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  void qdesigner_internal::ActionModel::remove(int row)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal11ActionModel6removeEi', row,
    )

  @overload(int)
  def update(self, row: int) -> None:
    """
    Calls Qt's 'void qdesigner_internal::ActionModel::update(int row)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#update

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  void qdesigner_internal::ActionModel::update(int row)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal11ActionModel6updateEi', row,
    )

  @overload(QMimeData, Qt.DropAction, int, int, QModelIndex)
  @overload(NoneType, Qt.DropAction, int, int, QModelIndex)
  def dropMimeData(
      self,
      data: Optional[QMimeData],
      action: Qt.DropAction,
      row: int,
      column: int,
      parent: QModelIndex,
  ) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::ActionModel::dropMimeData(const
    QMimeData *data, Qt::DropAction action, int row, int column, const
    QModelIndex &parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html#dropMimeData

    Parameters
    ----------

    data : Optional[QMimeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    action : Qt.DropAction
      Passed on as its number.

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool qdesigner_internal::ActionModel::dropMimeData(const QMimeData
    #      *data, Qt::DropAction action, int row, int column, const
    #      QModelIndex &parent)
    ritual = (
        'ritual_ZN18qdesigner_internal11ActionModel12dropMimeDataEPK9QMimeD'
        'ataN2Qt10DropActionEiiRK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal11ActionModel12dropMimeDataEPK9'
          'QMimeDataN2Qt10DropActionEiiRK11QModelIndex')
    return self.uglySide.call(
        ritual,
        self._addressOf(data), action.value, row, column,
        self._valueOf(parent),
    )

  @overload(str, QAction)
  @overload(str, NoneType)
  def resourceImageDropped(
      self,
      path: str,
      action: Optional[QAction],
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::ActionModel::resourceImageDropped(const QString
    &path, QAction *action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-actionmodel.html

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::ActionModel::resourceImageDropped(const
    #      QString &path, QAction *action)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal11ActionModel20resourceImageDroppedER'
        'K7QStringP7QAction',
        path, self._addressOf(action),
    )
