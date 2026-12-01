"""
qdesigner_internal::NewPromotedClassPanel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_promotiondialog_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means qdesigner_internal::NewPromotedClassPanel to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtWidgets import QGroupBox

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class NewPromotedClassPanel(QGroupBox):
  """
  The cute side of Qt's qdesigner_internal::NewPromotedClassPanel: a plain
  Python object standing in front of one C++
  qdesigner_internal::NewPromotedClassPanel.

  It is built on the cute 'QGroupBox', as Qt's
  qdesigner_internal::NewPromotedClassPanel is built on Qt's QGroupBox, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::NewPromotedClassPanel that has a
  ritual and that Python can call so far, 12 names in all: 'metaObject',
  'promotedHeaderSuffix', 'setPromotedHeaderSuffix',
  'isPromotedHeaderLowerCase', 'setPromotedHeaderLowerCase', 'grabFocus',
  'chooseBaseClass', 'slotNameChanged', 'slotIncludeFileChanged', 'slotAdd',
  'slotReset', 'enableButtons'. None can be made from Python: one comes out
  of a function of another class that gives one back. The data members of
  Qt's qdesigner_internal::NewPromotedClassPanel that Python can read are
  attributes, 7 in all: 'm_promotedHeaderSuffix',
  'm_promotedHeaderLowerCase', 'm_baseClassCombo', 'm_classNameEdit',
  'm_includeFileEdit', 'm_globalIncludeCheckBox', 'm_addButton'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *qdesigner_internal::NewPromotedClassPanel::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    qdesigner_internal::NewPromotedClassPanel::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  6 of the 20 functions Qt declares: 2 not a gap; 2 the compiler refuses its
  ritual as it would be written here; 2 leans on 'qdesigner_internal.

  What to expect
  --------------

  - The C++ qdesigner_internal::NewPromotedClassPanel is created at the first
    use, not by 'qdesigner_internal::NewPromotedClassPanel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::NewPromotedClassPanel.
  - Qt tells when it has removed the C++
    qdesigner_internal::NewPromotedClassPanel. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
  - Each name of Qt's qdesigner_internal::NewPromotedClassPanel that has no
    cute function yet, '__init__', 'newPromotedClass', 'promotionParameters',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::NewPromotedClassPanel'
  #  The signals Qt declares in qdesigner_internal::NewPromotedClassPanel, by
  #  name; 'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('newPromotedClass',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::NewPromotedClassPanel, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_promotedHeaderSuffix = Field()
  m_promotedHeaderLowerCase = Field()
  m_baseClassCombo = Field()
  m_classNameEdit = Field()
  m_includeFileEdit = Field()
  m_globalIncludeCheckBox = Field()
  m_addButton = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_promotedHeaderSuffix.GET
  def _getM_promotedHeaderSuffix(self) -> str:
    """
    Reads Qt's data member 'QString
    qdesigner_internal::NewPromotedClassPanel::m_promotedHeaderSuffix'.
    """
    #  reads the data member QString
    #      qdesigner_internal::NewPromotedClassPanel::m_promotedHeaderSuffix
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal21NewPromotedClassPanel22m_promoted'
        'HeaderSuffix',
    )

  @m_promotedHeaderLowerCase.GET
  def _getM_promotedHeaderLowerCase(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::NewPromotedClassPanel::m_promotedHeaderLowerCase'.
    """
    #  reads the data member bool qdesigner_internal::NewPromotedClassPanel::
    #      m_promotedHeaderLowerCase
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal21NewPromotedClassPanel25m_promoted'
        'HeaderLowerCase',
    )

  @m_baseClassCombo.GET
  def _getM_baseClassCombo(self) -> Optional[QComboBox]:
    """
    Reads Qt's data member 'QComboBox *
    qdesigner_internal::NewPromotedClassPanel::m_baseClassCombo'.
    """
    #  reads the data member QComboBox *
    #      qdesigner_internal::NewPromotedClassPanel::m_baseClassCombo
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21NewPromotedClassPanel16m_baseClas'
        'sCombo',
    )
    from ..QtWidgets import QComboBox
    return QComboBox._cuteAt(address)

  @m_classNameEdit.GET
  def _getM_classNameEdit(self) -> Optional[QLineEdit]:
    """
    Reads Qt's data member 'QLineEdit *
    qdesigner_internal::NewPromotedClassPanel::m_classNameEdit'.
    """
    #  reads the data member QLineEdit *
    #      qdesigner_internal::NewPromotedClassPanel::m_classNameEdit
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21NewPromotedClassPanel15m_classNam'
        'eEdit',
    )
    from ..QtWidgets import QLineEdit
    return QLineEdit._cuteAt(address)

  @m_includeFileEdit.GET
  def _getM_includeFileEdit(self) -> Optional[QLineEdit]:
    """
    Reads Qt's data member 'QLineEdit *
    qdesigner_internal::NewPromotedClassPanel::m_includeFileEdit'.
    """
    #  reads the data member QLineEdit *
    #      qdesigner_internal::NewPromotedClassPanel::m_includeFileEdit
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21NewPromotedClassPanel17m_includeF'
        'ileEdit',
    )
    from ..QtWidgets import QLineEdit
    return QLineEdit._cuteAt(address)

  @m_globalIncludeCheckBox.GET
  def _getM_globalIncludeCheckBox(self) -> Optional[QCheckBox]:
    """
    Reads Qt's data member 'QCheckBox *
    qdesigner_internal::NewPromotedClassPanel::m_globalIncludeCheckBox'.
    """
    #  reads the data member QCheckBox *
    #      qdesigner_internal::NewPromotedClassPanel::m_globalIncludeCheckBox
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21NewPromotedClassPanel23m_globalIn'
        'cludeCheckBox',
    )
    from ..QtWidgets import QCheckBox
    return QCheckBox._cuteAt(address)

  @m_addButton.GET
  def _getM_addButton(self) -> Optional[QPushButton]:
    """
    Reads Qt's data member 'QPushButton *
    qdesigner_internal::NewPromotedClassPanel::m_addButton'.
    """
    #  reads the data member QPushButton *
    #      qdesigner_internal::NewPromotedClassPanel::m_addButton
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal21NewPromotedClassPanel11m_addButto'
        'n',
    )
    from ..QtWidgets import QPushButton
    return QPushButton._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *qdesigner_internal::NewPromotedClassPanel::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-newpromotedclasspanel.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *qdesigner_internal::NewPromotedClassPanel::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal21NewPromotedClassPanel10metaObjectE'
        'v',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def promotedHeaderSuffix(self) -> str:
    """
    Calls Qt's 'QString
    qdesigner_internal::NewPromotedClassPanel::promotedHeaderSuffix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-newpromotedclasspanel.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString
    #      qdesigner_internal::NewPromotedClassPanel::promotedHeaderSuffix()
    #      const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal21NewPromotedClassPanel20promotedHea'
        'derSuffixEv',
    )

  def isPromotedHeaderLowerCase(self) -> bool:
    """
    Calls Qt's 'bool
    qdesigner_internal::NewPromotedClassPanel::isPromotedHeaderLowerCase()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-newpromotedclasspanel.html
    """
    #  bool qdesigner_internal::NewPromotedClassPanel::
    #      isPromotedHeaderLowerCase() const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal21NewPromotedClassPanel25isPromotedH'
        'eaderLowerCaseEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_promotedHeaderSuffix.SET
  def _setM_promotedHeaderSuffix(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    qdesigner_internal::NewPromotedClassPanel::m_promotedHeaderSuffix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_promotedHeaderSuffix', value, str)
    #  writes the data member QString
    #      qdesigner_internal::NewPromotedClassPanel::m_promotedHeaderSuffix
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21NewPromotedClassPanel22m_promoted'
        'HeaderSuffix',
        value,
    )

  @m_promotedHeaderLowerCase.SET
  def _setM_promotedHeaderLowerCase(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::NewPromotedClassPanel::m_promotedHeaderLowerCase'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_promotedHeaderLowerCase', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::NewPromotedClassPanel::
    #      m_promotedHeaderLowerCase
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21NewPromotedClassPanel25m_promoted'
        'HeaderLowerCase',
        value,
    )

  @m_baseClassCombo.SET
  def _setM_baseClassCombo(self, value: QComboBox) -> None:
    """
    Writes Qt's data member 'QComboBox *
    qdesigner_internal::NewPromotedClassPanel::m_baseClassCombo'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QComboBox
    if not isinstance(value, (QComboBox, NoneType)):
      raise TypeException('m_baseClassCombo', value, QComboBox, NoneType)
    #  writes the data member QComboBox *
    #      qdesigner_internal::NewPromotedClassPanel::m_baseClassCombo
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21NewPromotedClassPanel16m_baseClas'
        'sCombo',
        self._addressOf(value),
    )

  @m_classNameEdit.SET
  def _setM_classNameEdit(self, value: QLineEdit) -> None:
    """
    Writes Qt's data member 'QLineEdit *
    qdesigner_internal::NewPromotedClassPanel::m_classNameEdit'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QLineEdit
    if not isinstance(value, (QLineEdit, NoneType)):
      raise TypeException('m_classNameEdit', value, QLineEdit, NoneType)
    #  writes the data member QLineEdit *
    #      qdesigner_internal::NewPromotedClassPanel::m_classNameEdit
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21NewPromotedClassPanel15m_classNam'
        'eEdit',
        self._addressOf(value),
    )

  @m_includeFileEdit.SET
  def _setM_includeFileEdit(self, value: QLineEdit) -> None:
    """
    Writes Qt's data member 'QLineEdit *
    qdesigner_internal::NewPromotedClassPanel::m_includeFileEdit'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QLineEdit
    if not isinstance(value, (QLineEdit, NoneType)):
      raise TypeException('m_includeFileEdit', value, QLineEdit, NoneType)
    #  writes the data member QLineEdit *
    #      qdesigner_internal::NewPromotedClassPanel::m_includeFileEdit
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21NewPromotedClassPanel17m_includeF'
        'ileEdit',
        self._addressOf(value),
    )

  @m_globalIncludeCheckBox.SET
  def _setM_globalIncludeCheckBox(self, value: QCheckBox) -> None:
    """
    Writes Qt's data member 'QCheckBox *
    qdesigner_internal::NewPromotedClassPanel::m_globalIncludeCheckBox'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QCheckBox
    if not isinstance(value, (QCheckBox, NoneType)):
      raise TypeException(
          'm_globalIncludeCheckBox', value, QCheckBox, NoneType)
    #  writes the data member QCheckBox *
    #      qdesigner_internal::NewPromotedClassPanel::m_globalIncludeCheckBox
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21NewPromotedClassPanel23m_globalIn'
        'cludeCheckBox',
        self._addressOf(value),
    )

  @m_addButton.SET
  def _setM_addButton(self, value: QPushButton) -> None:
    """
    Writes Qt's data member 'QPushButton *
    qdesigner_internal::NewPromotedClassPanel::m_addButton'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QPushButton
    if not isinstance(value, (QPushButton, NoneType)):
      raise TypeException('m_addButton', value, QPushButton, NoneType)
    #  writes the data member QPushButton *
    #      qdesigner_internal::NewPromotedClassPanel::m_addButton
    self.uglySide.call(
        'ritual_set_18qdesigner_internal21NewPromotedClassPanel11m_addButto'
        'n',
        self._addressOf(value),
    )

  @overload(str)
  def setPromotedHeaderSuffix(self, s: str) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::NewPromotedClassPanel::setPromotedHeaderSuffix(const
    QString &s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-newpromotedclasspanel.html

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::NewPromotedClassPanel::
    #      setPromotedHeaderSuffix(const QString &s)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal21NewPromotedClassPanel23setPromotedH'
        'eaderSuffixERK7QString',
        s,
    )

  @overload(bool)
  def setPromotedHeaderLowerCase(self, l: bool) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::NewPromotedClassPanel::setPromotedHeaderLowerCase(
    bool l)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-newpromotedclasspanel.html

    Parameters
    ----------

    l : bool
      Passed on as it is.
    """
    #  void qdesigner_internal::NewPromotedClassPanel::
    #      setPromotedHeaderLowerCase(bool l)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal21NewPromotedClassPanel26setPromotedH'
        'eaderLowerCaseEb',
        l,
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
    'qdesigner_internal::NewPromotedClassPanel::NewPromotedClassPanel(const
    QStringList &baseClasses, int selectedBaseClass, QWidget *parent)': leans
    on 'qdesigner_internal::NewPromotedClassPanel::staticMetaObject', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'qdesigner_internal.NewPromotedClassPanel.__init__' has no cute "
        "function yet. Qt's "
        "'qdesigner_internal::NewPromotedClassPanel::NewPromotedClassPanel(c"
        "onst QStringList &baseClasses, int selectedBaseClass, QWidget "
        "*parent)': leans on "
        "'qdesigner_internal::NewPromotedClassPanel::staticMetaObject', "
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

  def grabFocus(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::NewPromotedClassPanel::grabFocus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-newpromotedclasspanel.html
    """
    #  void qdesigner_internal::NewPromotedClassPanel::grabFocus()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal21NewPromotedClassPanel9grabFocusEv',
    )

  @overload(str)
  def chooseBaseClass(self, baseClass: str) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::NewPromotedClassPanel::chooseBaseClass(const QString
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-newpromotedclasspanel.html

    Parameters
    ----------

    baseClass : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::NewPromotedClassPanel::chooseBaseClass(const
    #      QString &a0)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal21NewPromotedClassPanel15chooseBaseCl'
        'assERK7QString',
        baseClass,
    )

  @overload(str)
  def slotNameChanged(self, className: str) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::NewPromotedClassPanel::slotNameChanged(const QString
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-newpromotedclasspanel.html

    Parameters
    ----------

    className : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::NewPromotedClassPanel::slotNameChanged(const
    #      QString &a0)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal21NewPromotedClassPanel15slotNameChan'
        'gedERK7QString',
        className,
    )

  @overload(str)
  def slotIncludeFileChanged(self, a0: str) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::NewPromotedClassPanel::slotIncludeFileChanged(const
    QString &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-newpromotedclasspanel.html

    Parameters
    ----------

    a0 : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void
    #      qdesigner_internal::NewPromotedClassPanel::slotIncludeFileChanged(
    #      const QString &a0)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal21NewPromotedClassPanel22slotIncludeF'
        'ileChangedERK7QString',
        a0,
    )

  def slotAdd(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::NewPromotedClassPanel::slotAdd()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-newpromotedclasspanel.html
    """
    #  void qdesigner_internal::NewPromotedClassPanel::slotAdd()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal21NewPromotedClassPanel7slotAddEv',
    )

  def slotReset(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::NewPromotedClassPanel::slotReset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-newpromotedclasspanel.html
    """
    #  void qdesigner_internal::NewPromotedClassPanel::slotReset()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal21NewPromotedClassPanel9slotResetEv',
    )

  def enableButtons(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::NewPromotedClassPanel::enableButtons()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-newpromotedclasspanel.html
    """
    #  void qdesigner_internal::NewPromotedClassPanel::enableButtons()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal21NewPromotedClassPanel13enableButton'
        'sEv',
    )

  @staticmethod
  def newPromotedClass(*__, **_) -> Never:
    """
    Qt's 'void
    qdesigner_internal::NewPromotedClassPanel::newPromotedClass(const
    PromotionParameters &a0, bool *ok)': the compiler refuses its ritual as
    it would be written here: unknown type name 'PromotionParameters'; did
    you mean 'qdesigner_internal::PromotionParameters'?.
    """
    raise NotImplementedError(
        "'qdesigner_internal.NewPromotedClassPanel.newPromotedClass' has no "
        "cute function yet. Qt's 'void "
        "qdesigner_internal::NewPromotedClassPanel::newPromotedClass(const "
        "PromotionParameters &a0, bool *ok)': the compiler refuses its "
        "ritual as it would be written here: unknown type name "
        "'PromotionParameters'; did you mean "
        "'qdesigner_internal::PromotionParameters'?.")

  @staticmethod
  def promotionParameters(*__, **_) -> Never:
    """
    Qt's 'PromotionParameters
    qdesigner_internal::NewPromotedClassPanel::promotionParameters() const':
    the compiler refuses its ritual as it would be written here: unknown type
    name 'PromotionParameters'; did you mean
    'qdesigner_internal::PromotionParameters'?.
    """
    raise NotImplementedError(
        "'qdesigner_internal.NewPromotedClassPanel.promotionParameters' has "
        "no cute function yet. Qt's 'PromotionParameters "
        "qdesigner_internal::NewPromotedClassPanel::promotionParameters() "
        "const': the compiler refuses its ritual as it would be written "
        "here: unknown type name 'PromotionParameters'; did you mean "
        "'qdesigner_internal::PromotionParameters'?.")
