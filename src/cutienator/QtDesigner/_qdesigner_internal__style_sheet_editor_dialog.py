"""
qdesigner_internal::StyleSheetEditorDialog binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/stylesheeteditor_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::StyleSheetEditorDialog to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtWidgets import QDialog, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPoint
  from ..QtGui import QKeyEvent
  from ..QtWidgets import QDialogButtonBox
  from . import QDesignerFormEditorInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormEditorInterface = WAIT['QDesignerFormEditorInterface']
  QKeyEvent = WAIT['QKeyEvent']
  QPoint = WAIT['QPoint']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class StyleSheetEditorDialog(QDialog):
  """
  The cute side of Qt's qdesigner_internal::StyleSheetEditorDialog: a plain
  Python object standing in front of one C++
  qdesigner_internal::StyleSheetEditorDialog.

  It is built on the cute 'QDialog', as Qt's
  qdesigner_internal::StyleSheetEditorDialog is built on Qt's QDialog, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::StyleSheetEditorDialog that has
  a ritual and that Python can call so far, 16 names in all: 'metaObject',
  'tr', 'text', 'setText', 'isStyleSheetValid', 'validateStyleSheet',
  'slotContextMenuRequested', 'slotAddResource', 'slotAddGradient',
  'slotAddColor', 'slotAddFont', 'slotRequestHelp', 'keyPressEvent',
  'buttonBox', 'setOkButtonEnabled', 'insertCssProperty'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  qdesigner_internal::StyleSheetEditorDialog that Python can read are
  attributes, 10 in all: 'm_buttonBox', 'm_editor', 'm_findWidget',
  'm_validityLabel', 'm_core', 'm_addResourceAction', 'm_addGradientAction',
  'm_addColorAction', 'm_addFontAction', 'm_findAction'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *qdesigner_internal::StyleSheetEditorDialog::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    qdesigner_internal::StyleSheetEditorDialog::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'qdesigner_internal::StyleSheetEditorDialog::~StyleSheetEditorDialog()':
    the destructor: Python never removes a C++
    qdesigner_internal::StyleSheetEditorDialog.
  - Qt's 'writes the data member TextEditFindWidget *
    qdesigner_internal::StyleSheetEditorDialog::m_findWidget': a data member
    of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 22 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ qdesigner_internal::StyleSheetEditorDialog is created at the
    first use, not by 'qdesigner_internal::StyleSheetEditorDialog(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::StyleSheetEditorDialog.
  - Qt tells when it has removed the C++
    qdesigner_internal::StyleSheetEditorDialog. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The enums Qt writes inside qdesigner_internal::StyleSheetEditorDialog,
  #  each a class in here as in C++, and the names Qt has for the
  #  combinations of its flags enums.

  class Mode(CuteNum):
    """
    The enum 'qdesigner_internal::StyleSheetEditorDialog::Mode' of Qt, with
    the 2 names Qt gives in it.
    """

    ModeGlobal = Kee[int](0)
    ModePerForm = Kee[int](1)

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
    Calls Qt's 'QString qdesigner_internal::StyleSheetEditorDialog::tr(const
    char *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html#tr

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
    #  QString qdesigner_internal::StyleSheetEditorDialog::tr(const char *s,
    #      const char *c, int n)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialog2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(str)
  def isStyleSheetValid(styleSheet: str) -> bool:
    """
    Calls Qt's 'bool
    qdesigner_internal::StyleSheetEditorDialog::isStyleSheetValid(const
    QString &styleSheet)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html

    Parameters
    ----------

    styleSheet : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool qdesigner_internal::StyleSheetEditorDialog::isStyleSheetValid(
    #      const QString &styleSheet)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialog17isStyleShee'
        'tValidERK7QString',
        styleSheet,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::StyleSheetEditorDialog'

  #  A C++ qdesigner_internal::StyleSheetEditorDialog Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_StyleSheetEditorDialog'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::StyleSheetEditorDialog,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_buttonBox = Field()
  m_editor = Field()
  m_findWidget = Field()
  m_validityLabel = Field()
  m_core = Field()
  m_addResourceAction = Field()
  m_addGradientAction = Field()
  m_addColorAction = Field()
  m_addFontAction = Field()
  m_findAction = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_buttonBox.GET
  def _getM_buttonBox(self) -> Optional[QDialogButtonBox]:
    """
    Reads Qt's data member 'QDialogButtonBox *
    qdesigner_internal::StyleSheetEditorDialog::m_buttonBox'.
    """
    #  reads the data member QDialogButtonBox *
    #      qdesigner_internal::StyleSheetEditorDialog::m_buttonBox
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22StyleSheetEditorDialog11m_buttonB'
        'ox',
    )
    from ..QtWidgets import QDialogButtonBox
    return QDialogButtonBox._cuteAt(address)

  @m_editor.GET
  def _getM_editor(self) -> Optional[qdesigner_internal.StyleSheetEditor]:
    """
    Reads Qt's data member 'qdesigner_internal::StyleSheetEditor *
    qdesigner_internal::StyleSheetEditorDialog::m_editor'.
    """
    #  reads the data member StyleSheetEditor *
    #      qdesigner_internal::StyleSheetEditorDialog::m_editor
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22StyleSheetEditorDialog8m_editor',
    )
    return qdesigner_internal.StyleSheetEditor._cuteAt(address)

  @m_findWidget.GET
  def _getM_findWidget(self) -> Optional[int]:
    """
    Reads Qt's data member 'TextEditFindWidget *
    qdesigner_internal::StyleSheetEditorDialog::m_findWidget'.
    """
    #  reads the data member TextEditFindWidget *
    #      qdesigner_internal::StyleSheetEditorDialog::m_findWidget
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal22StyleSheetEditorDialog12m_findWid'
        'get',
    )

  @m_validityLabel.GET
  def _getM_validityLabel(self) -> Optional[QLabel]:
    """
    Reads Qt's data member 'QLabel *
    qdesigner_internal::StyleSheetEditorDialog::m_validityLabel'.
    """
    #  reads the data member QLabel *
    #      qdesigner_internal::StyleSheetEditorDialog::m_validityLabel
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22StyleSheetEditorDialog15m_validit'
        'yLabel',
    )
    from ..QtWidgets import QLabel
    return QLabel._cuteAt(address)

  @m_core.GET
  def _getM_core(self) -> Optional[QDesignerFormEditorInterface]:
    """
    Reads Qt's data member 'QDesignerFormEditorInterface *
    qdesigner_internal::StyleSheetEditorDialog::m_core'.
    """
    #  reads the data member QDesignerFormEditorInterface *
    #      qdesigner_internal::StyleSheetEditorDialog::m_core
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22StyleSheetEditorDialog6m_core',
    )
    from . import QDesignerFormEditorInterface
    return QDesignerFormEditorInterface._cuteAt(address)

  @m_addResourceAction.GET
  def _getM_addResourceAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::StyleSheetEditorDialog::m_addResourceAction'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::StyleSheetEditorDialog::m_addResourceAction
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22StyleSheetEditorDialog19m_addReso'
        'urceAction',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_addGradientAction.GET
  def _getM_addGradientAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::StyleSheetEditorDialog::m_addGradientAction'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::StyleSheetEditorDialog::m_addGradientAction
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22StyleSheetEditorDialog19m_addGrad'
        'ientAction',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_addColorAction.GET
  def _getM_addColorAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::StyleSheetEditorDialog::m_addColorAction'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::StyleSheetEditorDialog::m_addColorAction
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22StyleSheetEditorDialog16m_addColo'
        'rAction',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_addFontAction.GET
  def _getM_addFontAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::StyleSheetEditorDialog::m_addFontAction'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::StyleSheetEditorDialog::m_addFontAction
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22StyleSheetEditorDialog15m_addFont'
        'Action',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_findAction.GET
  def _getM_findAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction *
    qdesigner_internal::StyleSheetEditorDialog::m_findAction'.
    """
    #  reads the data member QAction *
    #      qdesigner_internal::StyleSheetEditorDialog::m_findAction
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22StyleSheetEditorDialog12m_findAct'
        'ion',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *qdesigner_internal::StyleSheetEditorDialog::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *qdesigner_internal::StyleSheetEditorDialog::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal22StyleSheetEditorDialog10metaObject'
        'Ev',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def text(self) -> str:
    """
    Calls Qt's 'QString qdesigner_internal::StyleSheetEditorDialog::text()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString qdesigner_internal::StyleSheetEditorDialog::text() const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal22StyleSheetEditorDialog4textEv',
    )

  def buttonBox(self) -> Optional[QDialogButtonBox]:
    """
    Calls Qt's 'QDialogButtonBox
    *qdesigner_internal::StyleSheetEditorDialog::buttonBox() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html

    Returns
    -------

    Optional[QDialogButtonBox]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDialogButtonBox
    #      *qdesigner_internal::StyleSheetEditorDialog::buttonBox() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal22StyleSheetEditorDialog9buttonBoxEv',
    )
    from ..QtWidgets import QDialogButtonBox
    return QDialogButtonBox._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_buttonBox.SET
  def _setM_buttonBox(self, value: QDialogButtonBox) -> None:
    """
    Writes Qt's data member 'QDialogButtonBox *
    qdesigner_internal::StyleSheetEditorDialog::m_buttonBox'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QDialogButtonBox
    if not isinstance(value, (QDialogButtonBox, NoneType)):
      raise TypeException('m_buttonBox', value, QDialogButtonBox, NoneType)
    #  writes the data member QDialogButtonBox *
    #      qdesigner_internal::StyleSheetEditorDialog::m_buttonBox
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22StyleSheetEditorDialog11m_buttonB'
        'ox',
        self._addressOf(value),
    )

  @m_editor.SET
  def _setM_editor(self, value: qdesigner_internal.StyleSheetEditor) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::StyleSheetEditor *
    qdesigner_internal::StyleSheetEditorDialog::m_editor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (qdesigner_internal.StyleSheetEditor, NoneType)):
      raise TypeException(
          'm_editor', value, qdesigner_internal.StyleSheetEditor, NoneType)
    #  writes the data member StyleSheetEditor *
    #      qdesigner_internal::StyleSheetEditorDialog::m_editor
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22StyleSheetEditorDialog8m_editor',
        self._addressOf(value),
    )

  @m_validityLabel.SET
  def _setM_validityLabel(self, value: QLabel) -> None:
    """
    Writes Qt's data member 'QLabel *
    qdesigner_internal::StyleSheetEditorDialog::m_validityLabel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QLabel
    if not isinstance(value, (QLabel, NoneType)):
      raise TypeException('m_validityLabel', value, QLabel, NoneType)
    #  writes the data member QLabel *
    #      qdesigner_internal::StyleSheetEditorDialog::m_validityLabel
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22StyleSheetEditorDialog15m_validit'
        'yLabel',
        self._addressOf(value),
    )

  @m_core.SET
  def _setM_core(self, value: QDesignerFormEditorInterface) -> None:
    """
    Writes Qt's data member 'QDesignerFormEditorInterface *
    qdesigner_internal::StyleSheetEditorDialog::m_core'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QDesignerFormEditorInterface
    if not isinstance(value, (QDesignerFormEditorInterface, NoneType)):
      raise TypeException(
          'm_core', value, QDesignerFormEditorInterface, NoneType)
    #  writes the data member QDesignerFormEditorInterface *
    #      qdesigner_internal::StyleSheetEditorDialog::m_core
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22StyleSheetEditorDialog6m_core',
        self._addressOf(value),
    )

  @m_addResourceAction.SET
  def _setM_addResourceAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::StyleSheetEditorDialog::m_addResourceAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_addResourceAction', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::StyleSheetEditorDialog::m_addResourceAction
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22StyleSheetEditorDialog19m_addReso'
        'urceAction',
        self._addressOf(value),
    )

  @m_addGradientAction.SET
  def _setM_addGradientAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::StyleSheetEditorDialog::m_addGradientAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_addGradientAction', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::StyleSheetEditorDialog::m_addGradientAction
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22StyleSheetEditorDialog19m_addGrad'
        'ientAction',
        self._addressOf(value),
    )

  @m_addColorAction.SET
  def _setM_addColorAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::StyleSheetEditorDialog::m_addColorAction'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_addColorAction', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::StyleSheetEditorDialog::m_addColorAction
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22StyleSheetEditorDialog16m_addColo'
        'rAction',
        self._addressOf(value),
    )

  @m_addFontAction.SET
  def _setM_addFontAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::StyleSheetEditorDialog::m_addFontAction'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_addFontAction', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::StyleSheetEditorDialog::m_addFontAction
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22StyleSheetEditorDialog15m_addFont'
        'Action',
        self._addressOf(value),
    )

  @m_findAction.SET
  def _setM_findAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction *
    qdesigner_internal::StyleSheetEditorDialog::m_findAction'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_findAction', value, QAction, NoneType)
    #  writes the data member QAction *
    #      qdesigner_internal::StyleSheetEditorDialog::m_findAction
    self.uglySide.call(
        'ritual_set_18qdesigner_internal22StyleSheetEditorDialog12m_findAct'
        'ion',
        self._addressOf(value),
    )

  @overload(str)
  def setText(self, t: str) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::StyleSheetEditorDialog::setText(const QString &t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html

    Parameters
    ----------

    t : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::StyleSheetEditorDialog::setText(const QString
    #      &t)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialog7setTextERK7Q'
        'String',
        t,
    )

  @overload(bool)
  def setOkButtonEnabled(self, v: bool) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::StyleSheetEditorDialog::setOkButtonEnabled(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void qdesigner_internal::StyleSheetEditorDialog::setOkButtonEnabled(
    #      bool v)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialog18setOkButton'
        'EnabledEb',
        v,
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

  @overload(QDesignerFormEditorInterface, QWidget)
  @overload(QDesignerFormEditorInterface, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  @overload(QDesignerFormEditorInterface, QWidget, Mode)
  @overload(QDesignerFormEditorInterface, NoneType, Mode)
  @overload(NoneType, QWidget, Mode)
  @overload(NoneType, NoneType, Mode)
  def __init__(
      self,
      core: Optional[QDesignerFormEditorInterface],
      parent: Optional[QWidget],
      mode: Mode = Mode.ModePerForm,
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::StyleSheetEditorDialog::StyleSheetEditorDialog(
    QDesignerFormEditorInterface *core, QWidget *parent, Mode mode)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mode : Mode
      Passed on as its number. May be left out, as in Qt: it is then
      Mode.ModePerForm.
    """
    #  qdesigner_internal::StyleSheetEditorDialog::
    #      StyleSheetEditorDialog(QDesignerFormEditorInterface *core, QWidget
    #      *parent, Mode mode)
    self._noteCreation(StyleSheetEditorDialog, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialogC1EP28QDesign'
        'erFormEditorInterfaceP7QWidgetNS0_4ModeE',
        self._addressOf(core), self._addressOf(parent), mode.value,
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

  def validateStyleSheet(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::StyleSheetEditorDialog::validateStyleSheet()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html
    """
    #  void qdesigner_internal::StyleSheetEditorDialog::validateStyleSheet()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialog18validateSty'
        'leSheetEv',
    )

  @overload(QPoint)
  def slotContextMenuRequested(self, pos: QPoint) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::StyleSheetEditorDialog::slotContextMenuRequested(
    const QPoint &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void qdesigner_internal::StyleSheetEditorDialog::
    #      slotContextMenuRequested(const QPoint &pos)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialog24slotContext'
        'MenuRequestedERK6QPoint',
        self._valueOf(pos),
    )

  @overload(str)
  def slotAddResource(self, property: str) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::StyleSheetEditorDialog::slotAddResource(const QString
    &property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html

    Parameters
    ----------

    property : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::StyleSheetEditorDialog::slotAddResource(const
    #      QString &property)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialog15slotAddReso'
        'urceERK7QString',
        property,
    )

  @overload(str)
  def slotAddGradient(self, property: str) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::StyleSheetEditorDialog::slotAddGradient(const QString
    &property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html

    Parameters
    ----------

    property : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::StyleSheetEditorDialog::slotAddGradient(const
    #      QString &property)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialog15slotAddGrad'
        'ientERK7QString',
        property,
    )

  @overload(str)
  def slotAddColor(self, property: str) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::StyleSheetEditorDialog::slotAddColor(const QString
    &property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html

    Parameters
    ----------

    property : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::StyleSheetEditorDialog::slotAddColor(const
    #      QString &property)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialog12slotAddColo'
        'rERK7QString',
        property,
    )

  def slotAddFont(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::StyleSheetEditorDialog::slotAddFont()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html
    """
    #  void qdesigner_internal::StyleSheetEditorDialog::slotAddFont()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialog11slotAddFont'
        'Ev',
    )

  def slotRequestHelp(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::StyleSheetEditorDialog::slotRequestHelp()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html
    """
    #  void qdesigner_internal::StyleSheetEditorDialog::slotRequestHelp()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialog15slotRequest'
        'HelpEv',
    )

  @overload(QKeyEvent)
  @overload(NoneType)
  def keyPressEvent(self, e: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::StyleSheetEditorDialog::keyPressEvent(QKeyEvent
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html

    Parameters
    ----------

    e : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::StyleSheetEditorDialog::keyPressEvent(
    #      QKeyEvent *a0)
    ritual = (
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialog13keyPressEve'
        'ntEP9QKeyEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal22StyleSheetEditorDialog13keyPr'
          'essEventEP9QKeyEvent')
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(str, str)
  def insertCssProperty(self, name: str, value: str) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::StyleSheetEditorDialog::insertCssProperty(const
    QString &name, const QString &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheeteditordialog.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::StyleSheetEditorDialog::insertCssProperty(
    #      const QString &name, const QString &value)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22StyleSheetEditorDialog17insertCssPr'
        'opertyERK7QStringS3_',
        name, value,
    )
