"""
qdesigner_internal::QDesignerPromotionDialog binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_promotiondialog_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means qdesigner_internal::QDesignerPromotionDialog to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from ..QtWidgets import QDialog

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QItemSelection, QMetaObject, QPoint
  from . import QDesignerPromotionInterface
  from . import QDesignerWidgetDataBaseItemInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerPromotionInterface = WAIT['QDesignerPromotionInterface']
  QDesignerWidgetDataBaseItemInterface = WAIT['QDesignerWidgetDataBaseItemInterface']
  QItemSelection = WAIT['QItemSelection']
  QPoint = WAIT['QPoint']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesignerPromotionDialog(QDialog):
  """
  The cute side of Qt's qdesigner_internal::QDesignerPromotionDialog: a plain
  Python object standing in front of one C++
  qdesigner_internal::QDesignerPromotionDialog.

  It is built on the cute 'QDialog', as Qt's
  qdesigner_internal::QDesignerPromotionDialog is built on Qt's QDialog, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::QDesignerPromotionDialog that
  has a ritual and that Python can call so far, 12 names in all:
  'metaObject', 'baseClassNames', 'selectedBaseClassChanged', 'slotRemove',
  'slotAcceptPromoteTo', 'slotSelectionChanged', 'slotIncludeFileChanged',
  'slotClassNameChanged', 'slotUpdateFromWidgetDatabase',
  'slotTreeViewContextMenu', 'slotEditSignalsSlots', 'databaseItemAt'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's
  qdesigner_internal::QDesignerPromotionDialog that Python can read are
  attributes, 10 in all: 'm_mode', 'm_promotableWidgetClassName', 'm_core',
  'm_promoteTo', 'm_promotion', 'm_model', 'm_treeView', 'm_buttonBox',
  'm_removeButton', 'm_lastSelectedBaseClass'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    *qdesigner_internal::QDesignerPromotionDialog::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    qdesigner_internal::QDesignerPromotionDialog::qt_metacall(QMetaObject::
    Call a0, int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  8 of the 22 functions Qt declares: 5 leans on 'qdesigner_internal; 2 not a
  gap; 1 the compiler refuses its ritual as it would be written here.

  What to expect
  --------------

  - The C++ qdesigner_internal::QDesignerPromotionDialog is created at the
    first use, not by 'qdesigner_internal::QDesignerPromotionDialog(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    qdesigner_internal::QDesignerPromotionDialog.
  - Qt tells when it has removed the C++
    qdesigner_internal::QDesignerPromotionDialog. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's qdesigner_internal::QDesignerPromotionDialog that has
    no cute function yet, '__init__', 'createButtonBox',
    'delayedUpdateFromWidgetDatabase', 'displayError',
    'slotNewPromotedClass', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside qdesigner_internal::QDesignerPromotionDialog,
  #  each a class in here as in C++, and the names Qt has for the
  #  combinations of its flags enums.

  class Mode(CuteNum):
    """
    The enum 'qdesigner_internal::QDesignerPromotionDialog::Mode' of Qt, with
    the 2 names Qt gives in it.
    """

    ModeEdit = Kee[int](0)
    ModeEditChooseClass = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QDesignerPromotionInterface)
  @overload(NoneType)
  def baseClassNames(
      promotion: Optional[QDesignerPromotionInterface],
  ) -> QStringList:
    """
    Calls Qt's 'const QStringList
    &qdesigner_internal::QDesignerPromotionDialog::baseClassNames(const
    QDesignerPromotionInterface *promotion)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerpromotiondialog.html

    Parameters
    ----------

    promotion : Optional[QDesignerPromotionInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QStringList
    #      &qdesigner_internal::QDesignerPromotionDialog::baseClassNames(
    #      const QDesignerPromotionInterface *promotion)
    address = Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal24QDesignerPromotionDialog14baseClass'
        'NamesEPK27QDesignerPromotionInterface',
        CuteMixin._addressOf(promotion),
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::QDesignerPromotionDialog'
  #  The signals Qt declares in qdesigner_internal::QDesignerPromotionDialog,
  #  by name; 'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('selectedBaseClassChanged',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::QDesignerPromotionDialog,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_mode = Field()
  m_promotableWidgetClassName = Field()
  m_core = Field()
  m_promoteTo = Field()
  m_promotion = Field()
  m_model = Field()
  m_treeView = Field()
  m_buttonBox = Field()
  m_removeButton = Field()
  m_lastSelectedBaseClass = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mode.GET
  def _getM_mode(self) -> Mode:
    """
    Reads Qt's data member
    'qdesigner_internal::QDesignerPromotionDialog::Mode
    qdesigner_internal::QDesignerPromotionDialog::m_mode'.
    """
    #  reads the data member const Mode
    #      qdesigner_internal::QDesignerPromotionDialog::m_mode
    return QDesignerPromotionDialog.Mode(self.uglySide.call(
        'ritual_get_18qdesigner_internal24QDesignerPromotionDialog6m_mode',
    ))

  @m_promotableWidgetClassName.GET
  def _getM_promotableWidgetClassName(self) -> str:
    """
    Reads Qt's data member 'QString
    qdesigner_internal::QDesignerPromotionDialog::m_promotableWidgetClassName'.
    """
    #  reads the data member const QString
    #      qdesigner_internal::QDesignerPromotionDialog::
    #      m_promotableWidgetClassName
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal24QDesignerPromotionDialog27m_promo'
        'tableWidgetClassName',
    )

  @m_core.GET
  def _getM_core(self) -> Optional[QDesignerFormEditorInterface]:
    """
    Reads Qt's data member 'QDesignerFormEditorInterface *
    qdesigner_internal::QDesignerPromotionDialog::m_core'.
    """
    #  reads the data member QDesignerFormEditorInterface *
    #      qdesigner_internal::QDesignerPromotionDialog::m_core
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal24QDesignerPromotionDialog6m_core',
    )
    from . import QDesignerFormEditorInterface
    return QDesignerFormEditorInterface._cuteAt(address)

  @m_promoteTo.GET
  def _getM_promoteTo(self) -> Optional[QString]:
    """
    Reads Qt's data member 'QString *
    qdesigner_internal::QDesignerPromotionDialog::m_promoteTo'.
    """
    #  reads the data member QString *
    #      qdesigner_internal::QDesignerPromotionDialog::m_promoteTo
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal24QDesignerPromotionDialog11m_promo'
        'teTo',
    )
    from ..QtCore import QString
    return QString._cuteAt(address)

  @m_promotion.GET
  def _getM_promotion(self) -> Optional[QDesignerPromotionInterface]:
    """
    Reads Qt's data member 'QDesignerPromotionInterface *
    qdesigner_internal::QDesignerPromotionDialog::m_promotion'.
    """
    #  reads the data member QDesignerPromotionInterface *
    #      qdesigner_internal::QDesignerPromotionDialog::m_promotion
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal24QDesignerPromotionDialog11m_promo'
        'tion',
    )
    from . import QDesignerPromotionInterface
    return QDesignerPromotionInterface._cuteAt(address)

  @m_model.GET
  def _getM_model(self) -> Optional[qdesigner_internal.PromotionModel]:
    """
    Reads Qt's data member 'qdesigner_internal::PromotionModel *
    qdesigner_internal::QDesignerPromotionDialog::m_model'.
    """
    #  reads the data member PromotionModel *
    #      qdesigner_internal::QDesignerPromotionDialog::m_model
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal24QDesignerPromotionDialog7m_model',
    )
    return qdesigner_internal.PromotionModel._cuteAt(address)

  @m_treeView.GET
  def _getM_treeView(self) -> Optional[QTreeView]:
    """
    Reads Qt's data member 'QTreeView *
    qdesigner_internal::QDesignerPromotionDialog::m_treeView'.
    """
    #  reads the data member QTreeView *
    #      qdesigner_internal::QDesignerPromotionDialog::m_treeView
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal24QDesignerPromotionDialog10m_treeV'
        'iew',
    )
    from ..QtWidgets import QTreeView
    return QTreeView._cuteAt(address)

  @m_buttonBox.GET
  def _getM_buttonBox(self) -> Optional[QDialogButtonBox]:
    """
    Reads Qt's data member 'QDialogButtonBox *
    qdesigner_internal::QDesignerPromotionDialog::m_buttonBox'.
    """
    #  reads the data member QDialogButtonBox *
    #      qdesigner_internal::QDesignerPromotionDialog::m_buttonBox
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal24QDesignerPromotionDialog11m_butto'
        'nBox',
    )
    from ..QtWidgets import QDialogButtonBox
    return QDialogButtonBox._cuteAt(address)

  @m_removeButton.GET
  def _getM_removeButton(self) -> Optional[QPushButton]:
    """
    Reads Qt's data member 'QPushButton *
    qdesigner_internal::QDesignerPromotionDialog::m_removeButton'.
    """
    #  reads the data member QPushButton *
    #      qdesigner_internal::QDesignerPromotionDialog::m_removeButton
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal24QDesignerPromotionDialog14m_remov'
        'eButton',
    )
    from ..QtWidgets import QPushButton
    return QPushButton._cuteAt(address)

  @m_lastSelectedBaseClass.GET
  def _getM_lastSelectedBaseClass(self) -> str:
    """
    Reads Qt's data member 'QString
    qdesigner_internal::QDesignerPromotionDialog::m_lastSelectedBaseClass'.
    """
    #  reads the data member QString
    #      qdesigner_internal::QDesignerPromotionDialog::
    #      m_lastSelectedBaseClass
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal24QDesignerPromotionDialog23m_lastS'
        'electedBaseClass',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *qdesigner_internal::QDesignerPromotionDialog::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerpromotiondialog.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *qdesigner_internal::QDesignerPromotionDialog::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal24QDesignerPromotionDialog10metaObje'
        'ctEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QItemSelection, int)
  def databaseItemAt(
      self,
      selected: QItemSelection,
      flags: int,
  ) -> Tuple[Optional[QDesignerWidgetDataBaseItemInterface], int]:
    """
    Calls Qt's 'QDesignerWidgetDataBaseItemInterface
    *qdesigner_internal::QDesignerPromotionDialog::databaseItemAt(const
    QItemSelection &a0, unsigned int &flags) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerpromotiondialog.html

    Parameters
    ----------

    selected : QItemSelection
      Passed on as a value: Qt reads the C++ QItemSelection, which stays
      Python's own.

    flags : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[Optional[QDesignerWidgetDataBaseItemInterface], int]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object. Then what Qt left in 'flags'.
    """
    #  QDesignerWidgetDataBaseItemInterface
    #      *qdesigner_internal::QDesignerPromotionDialog::databaseItemAt(
    #      const QItemSelection &a0, unsigned int &flags) const
    flags = ctypes.c_uint(flags)
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal24QDesignerPromotionDialog14database'
        'ItemAtERK14QItemSelectionRj',
        self._valueOf(selected), ctypes.addressof(flags),
    )
    from . import QDesignerWidgetDataBaseItemInterface
    given = QDesignerWidgetDataBaseItemInterface._cuteAt(address)
    return given, flags.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_core.SET
  def _setM_core(self, value: QDesignerFormEditorInterface) -> None:
    """
    Writes Qt's data member 'QDesignerFormEditorInterface *
    qdesigner_internal::QDesignerPromotionDialog::m_core'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QDesignerFormEditorInterface
    if not isinstance(value, (QDesignerFormEditorInterface, NoneType)):
      raise TypeException(
          'm_core', value, QDesignerFormEditorInterface, NoneType)
    #  writes the data member QDesignerFormEditorInterface *
    #      qdesigner_internal::QDesignerPromotionDialog::m_core
    self.uglySide.call(
        'ritual_set_18qdesigner_internal24QDesignerPromotionDialog6m_core',
        self._addressOf(value),
    )

  @m_promoteTo.SET
  def _setM_promoteTo(self, value: QString) -> None:
    """
    Writes Qt's data member 'QString *
    qdesigner_internal::QDesignerPromotionDialog::m_promoteTo'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QString
    if not isinstance(value, (QString, NoneType)):
      raise TypeException('m_promoteTo', value, QString, NoneType)
    #  writes the data member QString *
    #      qdesigner_internal::QDesignerPromotionDialog::m_promoteTo
    self.uglySide.call(
        'ritual_set_18qdesigner_internal24QDesignerPromotionDialog11m_promo'
        'teTo',
        self._addressOf(value),
    )

  @m_promotion.SET
  def _setM_promotion(self, value: QDesignerPromotionInterface) -> None:
    """
    Writes Qt's data member 'QDesignerPromotionInterface *
    qdesigner_internal::QDesignerPromotionDialog::m_promotion'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QDesignerPromotionInterface
    if not isinstance(value, (QDesignerPromotionInterface, NoneType)):
      raise TypeException(
          'm_promotion', value, QDesignerPromotionInterface, NoneType)
    #  writes the data member QDesignerPromotionInterface *
    #      qdesigner_internal::QDesignerPromotionDialog::m_promotion
    self.uglySide.call(
        'ritual_set_18qdesigner_internal24QDesignerPromotionDialog11m_promo'
        'tion',
        self._addressOf(value),
    )

  @m_model.SET
  def _setM_model(self, value: qdesigner_internal.PromotionModel) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::PromotionModel *
    qdesigner_internal::QDesignerPromotionDialog::m_model'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (qdesigner_internal.PromotionModel, NoneType)):
      raise TypeException(
          'm_model', value, qdesigner_internal.PromotionModel, NoneType)
    #  writes the data member PromotionModel *
    #      qdesigner_internal::QDesignerPromotionDialog::m_model
    self.uglySide.call(
        'ritual_set_18qdesigner_internal24QDesignerPromotionDialog7m_model',
        self._addressOf(value),
    )

  @m_treeView.SET
  def _setM_treeView(self, value: QTreeView) -> None:
    """
    Writes Qt's data member 'QTreeView *
    qdesigner_internal::QDesignerPromotionDialog::m_treeView'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QTreeView
    if not isinstance(value, (QTreeView, NoneType)):
      raise TypeException('m_treeView', value, QTreeView, NoneType)
    #  writes the data member QTreeView *
    #      qdesigner_internal::QDesignerPromotionDialog::m_treeView
    self.uglySide.call(
        'ritual_set_18qdesigner_internal24QDesignerPromotionDialog10m_treeV'
        'iew',
        self._addressOf(value),
    )

  @m_buttonBox.SET
  def _setM_buttonBox(self, value: QDialogButtonBox) -> None:
    """
    Writes Qt's data member 'QDialogButtonBox *
    qdesigner_internal::QDesignerPromotionDialog::m_buttonBox'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QDialogButtonBox
    if not isinstance(value, (QDialogButtonBox, NoneType)):
      raise TypeException('m_buttonBox', value, QDialogButtonBox, NoneType)
    #  writes the data member QDialogButtonBox *
    #      qdesigner_internal::QDesignerPromotionDialog::m_buttonBox
    self.uglySide.call(
        'ritual_set_18qdesigner_internal24QDesignerPromotionDialog11m_butto'
        'nBox',
        self._addressOf(value),
    )

  @m_removeButton.SET
  def _setM_removeButton(self, value: QPushButton) -> None:
    """
    Writes Qt's data member 'QPushButton *
    qdesigner_internal::QDesignerPromotionDialog::m_removeButton'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QPushButton
    if not isinstance(value, (QPushButton, NoneType)):
      raise TypeException('m_removeButton', value, QPushButton, NoneType)
    #  writes the data member QPushButton *
    #      qdesigner_internal::QDesignerPromotionDialog::m_removeButton
    self.uglySide.call(
        'ritual_set_18qdesigner_internal24QDesignerPromotionDialog14m_remov'
        'eButton',
        self._addressOf(value),
    )

  @m_lastSelectedBaseClass.SET
  def _setM_lastSelectedBaseClass(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    qdesigner_internal::QDesignerPromotionDialog::m_lastSelectedBaseClass'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_lastSelectedBaseClass', value, str)
    #  writes the data member QString
    #      qdesigner_internal::QDesignerPromotionDialog::
    #      m_lastSelectedBaseClass
    self.uglySide.call(
        'ritual_set_18qdesigner_internal24QDesignerPromotionDialog23m_lastS'
        'electedBaseClass',
        value,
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
    Qt's
    'qdesigner_internal::QDesignerPromotionDialog::QDesignerPromotionDialog(
    QDesignerFormEditorInterface *core, QWidget *parent, const QString
    &promotableWidgetClassName, QString *promoteTo)': leans on
    'qdesigner_internal::PromotionModel::classNameChanged(
    QDesignerWidgetDataBaseItemInterface*, QString const&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'qdesigner_internal.QDesignerPromotionDialog.__init__' has no cute "
        "function yet. Qt's "
        "'qdesigner_internal::QDesignerPromotionDialog::QDesignerPromotionDi"
        "alog(QDesignerFormEditorInterface *core, QWidget *parent, const "
        "QString &promotableWidgetClassName, QString *promoteTo)': leans on "
        "'qdesigner_internal::PromotionModel::classNameChanged(QDesignerWidg"
        "etDataBaseItemInterface*, QString const&)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  @overload(str)
  def selectedBaseClassChanged(self, a0: str) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::QDesignerPromotionDialog::selectedBaseClassChanged(
    const QString &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerpromotiondialog.html

    Parameters
    ----------

    a0 : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::QDesignerPromotionDialog::
    #      selectedBaseClassChanged(const QString &a0)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal24QDesignerPromotionDialog24selectedB'
        'aseClassChangedERK7QString',
        a0,
    )

  def slotRemove(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::QDesignerPromotionDialog::slotRemove()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerpromotiondialog.html
    """
    #  void qdesigner_internal::QDesignerPromotionDialog::slotRemove()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal24QDesignerPromotionDialog10slotRemov'
        'eEv',
    )

  def slotAcceptPromoteTo(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::QDesignerPromotionDialog::slotAcceptPromoteTo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerpromotiondialog.html
    """
    #  void
    #      qdesigner_internal::QDesignerPromotionDialog::slotAcceptPromoteTo(
    #      )
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal24QDesignerPromotionDialog19slotAccep'
        'tPromoteToEv',
    )

  @overload(QItemSelection, QItemSelection)
  def slotSelectionChanged(
      self,
      selected: QItemSelection,
      a1: QItemSelection,
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::QDesignerPromotionDialog::slotSelectionChanged(const
    QItemSelection &a0, const QItemSelection &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerpromotiondialog.html

    Parameters
    ----------

    selected : QItemSelection
      Passed on as a value: Qt reads the C++ QItemSelection, which stays
      Python's own.

    a1 : QItemSelection
      Passed on as a value: Qt reads the C++ QItemSelection, which stays
      Python's own.
    """
    #  void qdesigner_internal::QDesignerPromotionDialog::
    #      slotSelectionChanged(const QItemSelection &a0, const
    #      QItemSelection &a1)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal24QDesignerPromotionDialog20slotSelec'
        'tionChangedERK14QItemSelectionS3_',
        self._valueOf(selected), self._valueOf(a1),
    )

  @overload(QDesignerWidgetDataBaseItemInterface, str)
  @overload(NoneType, str)
  def slotIncludeFileChanged(
      self,
      dbItem: Optional[QDesignerWidgetDataBaseItemInterface],
      includeFile: str,
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::QDesignerPromotionDialog::slotIncludeFileChanged(
    QDesignerWidgetDataBaseItemInterface *a0, const QString &includeFile)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerpromotiondialog.html

    Parameters
    ----------

    dbItem : Optional[QDesignerWidgetDataBaseItemInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    includeFile : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::QDesignerPromotionDialog::
    #      slotIncludeFileChanged(QDesignerWidgetDataBaseItemInterface *a0,
    #      const QString &includeFile)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal24QDesignerPromotionDialog22slotInclu'
        'deFileChangedEP36QDesignerWidgetDataBaseItemInterfaceRK7QString',
        self._addressOf(dbItem), includeFile,
    )

  @overload(QDesignerWidgetDataBaseItemInterface, str)
  @overload(NoneType, str)
  def slotClassNameChanged(
      self,
      dbItem: Optional[QDesignerWidgetDataBaseItemInterface],
      newName: str,
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::QDesignerPromotionDialog::slotClassNameChanged(
    QDesignerWidgetDataBaseItemInterface *a0, const QString &newName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerpromotiondialog.html

    Parameters
    ----------

    dbItem : Optional[QDesignerWidgetDataBaseItemInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::QDesignerPromotionDialog::
    #      slotClassNameChanged(QDesignerWidgetDataBaseItemInterface *a0,
    #      const QString &newName)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal24QDesignerPromotionDialog20slotClass'
        'NameChangedEP36QDesignerWidgetDataBaseItemInterfaceRK7QString',
        self._addressOf(dbItem), newName,
    )

  def slotUpdateFromWidgetDatabase(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::QDesignerPromotionDialog::
    slotUpdateFromWidgetDatabase()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerpromotiondialog.html
    """
    #  void qdesigner_internal::QDesignerPromotionDialog::
    #      slotUpdateFromWidgetDatabase()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal24QDesignerPromotionDialog28slotUpdat'
        'eFromWidgetDatabaseEv',
    )

  @overload(QPoint)
  def slotTreeViewContextMenu(self, pos: QPoint) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::QDesignerPromotionDialog::slotTreeViewContextMenu(
    const QPoint &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerpromotiondialog.html

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void qdesigner_internal::QDesignerPromotionDialog::
    #      slotTreeViewContextMenu(const QPoint &a0)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal24QDesignerPromotionDialog23slotTreeV'
        'iewContextMenuERK6QPoint',
        self._valueOf(pos),
    )

  def slotEditSignalsSlots(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::QDesignerPromotionDialog::slotEditSignalsSlots()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-qdesignerpromotiondialog.html
    """
    #  void qdesigner_internal::QDesignerPromotionDialog::
    #      slotEditSignalsSlots()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal24QDesignerPromotionDialog20slotEditS'
        'ignalsSlotsEv',
    )

  @staticmethod
  def createButtonBox(*__, **_) -> Never:
    """
    Qt's 'QDialogButtonBox
    *qdesigner_internal::QDesignerPromotionDialog::createButtonBox()': leans
    on 'qdesigner_internal::QDesignerPromotionDialog::staticMetaObject',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'qdesigner_internal.QDesignerPromotionDialog.createButtonBox' has "
        "no cute function yet. Qt's 'QDialogButtonBox "
        "*qdesigner_internal::QDesignerPromotionDialog::createButtonBox()': "
        "leans on "
        "'qdesigner_internal::QDesignerPromotionDialog::staticMetaObject', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def delayedUpdateFromWidgetDatabase(*__, **_) -> Never:
    """
    Qt's 'void qdesigner_internal::QDesignerPromotionDialog::
    delayedUpdateFromWidgetDatabase()': leans on
    'qdesigner_internal::PromotionModel::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'qdesigner_internal.QDesignerPromotionDialog.delayedUpdateFromWidge"
        "tDatabase' has no cute function yet. Qt's 'void "
        "qdesigner_internal::QDesignerPromotionDialog::delayedUpdateFromWidg"
        "etDatabase()': leans on "
        "'qdesigner_internal::PromotionModel::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def displayError(*__, **_) -> Never:
    """
    Qt's 'void
    qdesigner_internal::QDesignerPromotionDialog::displayError(const QString
    &message)': leans on
    'qdesigner_internal::QDesignerPromotionDialog::staticMetaObject', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'qdesigner_internal.QDesignerPromotionDialog.displayError' has no "
        "cute function yet. Qt's 'void "
        "qdesigner_internal::QDesignerPromotionDialog::displayError(const "
        "QString &message)': leans on "
        "'qdesigner_internal::QDesignerPromotionDialog::staticMetaObject', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def slotNewPromotedClass(*__, **_) -> Never:
    """
    Qt's 'void
    qdesigner_internal::QDesignerPromotionDialog::slotNewPromotedClass(const
    PromotionParameters &a0, bool *ok)': the compiler refuses its ritual as
    it would be written here: unknown type name 'PromotionParameters'; did
    you mean 'qdesigner_internal::PromotionParameters'?.
    """
    raise NotImplementedError(
        "'qdesigner_internal.QDesignerPromotionDialog.slotNewPromotedClass' "
        "has no cute function yet. Qt's 'void "
        "qdesigner_internal::QDesignerPromotionDialog::slotNewPromotedClass("
        "const PromotionParameters &a0, bool *ok)': the compiler refuses "
        "its ritual as it would be written here: unknown type name "
        "'PromotionParameters'; did you mean "
        "'qdesigner_internal::PromotionParameters'?.")
