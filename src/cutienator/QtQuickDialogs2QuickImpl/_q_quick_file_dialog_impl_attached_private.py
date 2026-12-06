"""
QQuickFileDialogImplAttachedPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickfiledialogimpl_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickFileDialogImplAttachedPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQuickFileDialogImplAttached


class QQuickFileDialogImplAttachedPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickFileDialogImplAttachedPrivate: a plain Python
  object standing in front of one C++ QQuickFileDialogImplAttachedPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QQuickFileDialogImplAttachedPrivate is built on Qt's QObjectPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickFileDialogImplAttachedPrivate that has a
  ritual and that Python can call so far, 3 names in all:
  'fileNameEditedByUser', 'fileNameEditingByUserFinished', 'q_func'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickFileDialogImplAttachedPrivate that Python can read are attributes, 9
  in all: 'buttonBox', 'nameFiltersComboBox', 'filterLabel',
  'fileDialogListView', 'breadcrumbBar', 'fileNameLabel',
  'fileNameTextField', 'overwriteConfirmationDialog', 'sideBar'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickFileDialogImplAttached
    *QQuickFileDialogImplAttachedPrivate::q_func() const': takes in Python
    what 'QQuickFileDialogImplAttached
    *QQuickFileDialogImplAttachedPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QQuickDialogButtonBox>
    QQuickFileDialogImplAttachedPrivate::buttonBox': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickComboBox>
    QQuickFileDialogImplAttachedPrivate::nameFiltersComboBox': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickLabel>
    QQuickFileDialogImplAttachedPrivate::filterLabel': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickListView>
    QQuickFileDialogImplAttachedPrivate::fileDialogListView': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickFolderBreadcrumbBar>
    QQuickFileDialogImplAttachedPrivate::breadcrumbBar': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickLabel>
    QQuickFileDialogImplAttachedPrivate::fileNameLabel': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickTextField>
    QQuickFileDialogImplAttachedPrivate::fileNameTextField': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickDialog>
    QQuickFileDialogImplAttachedPrivate::overwriteConfirmationDialog': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickSideBar>
    QQuickFileDialogImplAttachedPrivate::sideBar': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QQuickFileDialogImplAttachedPrivate is created at the first use,
    not by 'QQuickFileDialogImplAttachedPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickFileDialogImplAttachedPrivate.
  - Each name of Qt's QQuickFileDialogImplAttachedPrivate that has no cute
    function yet, 'fileDialogListViewCurrentIndexChanged',
    'nameFiltersComboBoxItemActivated', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickFileDialogImplAttachedPrivate'

  #  A C++ QQuickFileDialogImplAttachedPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickFileDialogImplAttachedPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickFileDialogImplAttachedPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  buttonBox = Field()
  nameFiltersComboBox = Field()
  filterLabel = Field()
  fileDialogListView = Field()
  breadcrumbBar = Field()
  fileNameLabel = Field()
  fileNameTextField = Field()
  overwriteConfirmationDialog = Field()
  sideBar = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buttonBox.GET
  def _getButtonBox(self) -> Optional[QQuickDialogButtonBox]:
    """
    Reads Qt's data member 'QPointer<QQuickDialogButtonBox>
    QQuickFileDialogImplAttachedPrivate::buttonBox'.
    """
    #  reads the data member QPointer<QQuickDialogButtonBox>
    #      QQuickFileDialogImplAttachedPrivate::buttonBox
    address = self.uglySide.call(
        'ritual_get_35QQuickFileDialogImplAttachedPrivate9buttonBox',
    )
    from ..QtQuickTemplates2 import QQuickDialogButtonBox
    return QQuickDialogButtonBox._cuteAt(address)

  @nameFiltersComboBox.GET
  def _getNameFiltersComboBox(self) -> Optional[QQuickComboBox]:
    """
    Reads Qt's data member 'QPointer<QQuickComboBox>
    QQuickFileDialogImplAttachedPrivate::nameFiltersComboBox'.
    """
    #  reads the data member QPointer<QQuickComboBox>
    #      QQuickFileDialogImplAttachedPrivate::nameFiltersComboBox
    address = self.uglySide.call(
        'ritual_get_35QQuickFileDialogImplAttachedPrivate19nameFiltersCombo'
        'Box',
    )
    from ..QtQuickTemplates2 import QQuickComboBox
    return QQuickComboBox._cuteAt(address)

  @filterLabel.GET
  def _getFilterLabel(self) -> Optional[QQuickLabel]:
    """
    Reads Qt's data member 'QPointer<QQuickLabel>
    QQuickFileDialogImplAttachedPrivate::filterLabel'.
    """
    #  reads the data member QPointer<QQuickLabel>
    #      QQuickFileDialogImplAttachedPrivate::filterLabel
    address = self.uglySide.call(
        'ritual_get_35QQuickFileDialogImplAttachedPrivate11filterLabel',
    )
    from ..QtQuickTemplates2 import QQuickLabel
    return QQuickLabel._cuteAt(address)

  @fileDialogListView.GET
  def _getFileDialogListView(self) -> Optional[QQuickListView]:
    """
    Reads Qt's data member 'QPointer<QQuickListView>
    QQuickFileDialogImplAttachedPrivate::fileDialogListView'.
    """
    #  reads the data member QPointer<QQuickListView>
    #      QQuickFileDialogImplAttachedPrivate::fileDialogListView
    address = self.uglySide.call(
        'ritual_get_35QQuickFileDialogImplAttachedPrivate18fileDialogListVi'
        'ew',
    )
    from ..QtQuick import QQuickListView
    return QQuickListView._cuteAt(address)

  @breadcrumbBar.GET
  def _getBreadcrumbBar(self) -> Optional[QQuickFolderBreadcrumbBar]:
    """
    Reads Qt's data member 'QPointer<QQuickFolderBreadcrumbBar>
    QQuickFileDialogImplAttachedPrivate::breadcrumbBar'.
    """
    #  reads the data member QPointer<QQuickFolderBreadcrumbBar>
    #      QQuickFileDialogImplAttachedPrivate::breadcrumbBar
    address = self.uglySide.call(
        'ritual_get_35QQuickFileDialogImplAttachedPrivate13breadcrumbBar',
    )
    from . import QQuickFolderBreadcrumbBar
    return QQuickFolderBreadcrumbBar._cuteAt(address)

  @fileNameLabel.GET
  def _getFileNameLabel(self) -> Optional[QQuickLabel]:
    """
    Reads Qt's data member 'QPointer<QQuickLabel>
    QQuickFileDialogImplAttachedPrivate::fileNameLabel'.
    """
    #  reads the data member QPointer<QQuickLabel>
    #      QQuickFileDialogImplAttachedPrivate::fileNameLabel
    address = self.uglySide.call(
        'ritual_get_35QQuickFileDialogImplAttachedPrivate13fileNameLabel',
    )
    from ..QtQuickTemplates2 import QQuickLabel
    return QQuickLabel._cuteAt(address)

  @fileNameTextField.GET
  def _getFileNameTextField(self) -> Optional[QQuickTextField]:
    """
    Reads Qt's data member 'QPointer<QQuickTextField>
    QQuickFileDialogImplAttachedPrivate::fileNameTextField'.
    """
    #  reads the data member QPointer<QQuickTextField>
    #      QQuickFileDialogImplAttachedPrivate::fileNameTextField
    address = self.uglySide.call(
        'ritual_get_35QQuickFileDialogImplAttachedPrivate17fileNameTextFiel'
        'd',
    )
    from ..QtQuickTemplates2 import QQuickTextField
    return QQuickTextField._cuteAt(address)

  @overwriteConfirmationDialog.GET
  def _getOverwriteConfirmationDialog(self) -> Optional[QQuickDialog]:
    """
    Reads Qt's data member 'QPointer<QQuickDialog>
    QQuickFileDialogImplAttachedPrivate::overwriteConfirmationDialog'.
    """
    #  reads the data member QPointer<QQuickDialog>
    #      QQuickFileDialogImplAttachedPrivate::overwriteConfirmationDialog
    address = self.uglySide.call(
        'ritual_get_35QQuickFileDialogImplAttachedPrivate27overwriteConfirm'
        'ationDialog',
    )
    from ..QtQuickTemplates2 import QQuickDialog
    return QQuickDialog._cuteAt(address)

  @sideBar.GET
  def _getSideBar(self) -> Optional[QQuickSideBar]:
    """
    Reads Qt's data member 'QPointer<QQuickSideBar>
    QQuickFileDialogImplAttachedPrivate::sideBar'.
    """
    #  reads the data member QPointer<QQuickSideBar>
    #      QQuickFileDialogImplAttachedPrivate::sideBar
    address = self.uglySide.call(
        'ritual_get_35QQuickFileDialogImplAttachedPrivate7sideBar',
    )
    from . import QQuickSideBar
    return QQuickSideBar._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's 'QQuickFileDialogImplAttachedPrivate::
    QQuickFileDialogImplAttachedPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfiledialogimplattachedprivate.html
    """
    #  QQuickFileDialogImplAttachedPrivate::
    #      QQuickFileDialogImplAttachedPrivate()
    self._noteCreation(
        QQuickFileDialogImplAttachedPrivate, lambda: Rituals.callFrom(
            'QtQuickDialogs2QuickImpl',
            'ritual_ZN35QQuickFileDialogImplAttachedPrivateC1Ev',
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

  def fileNameEditedByUser(self) -> None:
    """
    Calls Qt's 'void
    QQuickFileDialogImplAttachedPrivate::fileNameEditedByUser()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfiledialogimplattachedprivate.html
    """
    #  void QQuickFileDialogImplAttachedPrivate::fileNameEditedByUser()
    self.uglySide.call(
        'ritual_ZN35QQuickFileDialogImplAttachedPrivate20fileNameEditedByUs'
        'erEv',
    )

  def fileNameEditingByUserFinished(self) -> None:
    """
    Calls Qt's 'void
    QQuickFileDialogImplAttachedPrivate::fileNameEditingByUserFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfiledialogimplattachedprivate.html
    """
    #  void QQuickFileDialogImplAttachedPrivate::
    #      fileNameEditingByUserFinished()
    self.uglySide.call(
        'ritual_ZN35QQuickFileDialogImplAttachedPrivate29fileNameEditingByU'
        'serFinishedEv',
    )

  def q_func(self) -> Optional[QQuickFileDialogImplAttached]:
    """
    Calls Qt's 'QQuickFileDialogImplAttached
    *QQuickFileDialogImplAttachedPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfiledialogimplattachedprivate.html#q_func

    Returns
    -------

    Optional[QQuickFileDialogImplAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickFileDialogImplAttached
    #      *QQuickFileDialogImplAttachedPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN35QQuickFileDialogImplAttachedPrivate6q_funcEv',
    )
    from . import QQuickFileDialogImplAttached
    return QQuickFileDialogImplAttached._cuteAt(address)

  @staticmethod
  def fileDialogListViewCurrentIndexChanged(*__, **_) -> Never:
    """
    Qt's 'void QQuickFileDialogImplAttachedPrivate::
    fileDialogListViewCurrentIndexChanged()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'lcAttachedCurrentIndex'.
    """
    raise NotImplementedError(
        "'QQuickFileDialogImplAttachedPrivate.fileDialogListViewCurrentIndex"
        "Changed' has no cute function yet. Qt's 'void "
        "QQuickFileDialogImplAttachedPrivate::fileDialogListViewCurrentIndex"
        "Changed()': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'lcAttachedCurrentIndex'.")

  @staticmethod
  def nameFiltersComboBoxItemActivated(*__, **_) -> Never:
    """
    Qt's 'void
    QQuickFileDialogImplAttachedPrivate::nameFiltersComboBoxItemActivated(int
    index)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'lcAttachedNameFilters'.
    """
    raise NotImplementedError(
        "'QQuickFileDialogImplAttachedPrivate.nameFiltersComboBoxItemActivat"
        "ed' has no cute function yet. Qt's 'void "
        "QQuickFileDialogImplAttachedPrivate::nameFiltersComboBoxItemActivat"
        "ed(int index)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'lcAttachedNameFilters'.")
