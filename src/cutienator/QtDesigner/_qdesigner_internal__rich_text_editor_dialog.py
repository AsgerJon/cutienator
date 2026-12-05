"""
qdesigner_internal::RichTextEditorDialog binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/richtexteditor_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::RichTextEditorDialog to be private: it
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
from ..QtCore import Qt
from ..QtWidgets import QDialog, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QFont
  from . import QDesignerFormEditorInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormEditorInterface = WAIT['QDesignerFormEditorInterface']
  QFont = WAIT['QFont']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class RichTextEditorDialog(QDialog):
  """
  The cute side of Qt's qdesigner_internal::RichTextEditorDialog: a plain
  Python object standing in front of one C++
  qdesigner_internal::RichTextEditorDialog.

  It is built on the cute 'QDialog', as Qt's
  qdesigner_internal::RichTextEditorDialog is built on Qt's QDialog, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::RichTextEditorDialog that has a
  ritual and that Python can call so far, 9 names in all: 'metaObject', 'tr',
  'showDialog', 'setDefaultFont', 'setText', 'text', 'tabIndexChanged',
  'richTextChanged', 'sourceChanged'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's
  qdesigner_internal::RichTextEditorDialog that Python can read are
  attributes, 5 in all: 'm_text_edit', 'm_tab_widget', 'm_state', 'm_core',
  'm_initialTab'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *qdesigner_internal::RichTextEditorDialog::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    qdesigner_internal::RichTextEditorDialog::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'qdesigner_internal::RichTextEditorDialog::~RichTextEditorDialog()':
    the destructor: Python never removes a C++
    qdesigner_internal::RichTextEditorDialog.

  What has no ritual
  ------------------

  2 of the 15 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ qdesigner_internal::RichTextEditorDialog is created at the first
    use, not by 'qdesigner_internal::RichTextEditorDialog(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::RichTextEditorDialog.
  - Qt tells when it has removed the C++
    qdesigner_internal::RichTextEditorDialog. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
  """

  #  The enums Qt writes inside qdesigner_internal::RichTextEditorDialog,
  #  each a class in here as in C++, and the names Qt has for the
  #  combinations of its flags enums.

  class State(CuteNum):
    """
    The enum 'qdesigner_internal::RichTextEditorDialog::State' of Qt, with
    the 3 names Qt gives in it.
    """

    Clean = Kee[int](0)
    RichTextChanged = Kee[int](1)
    SourceChanged = Kee[int](2)

  class TabIndex(CuteNum):
    """
    The enum 'qdesigner_internal::RichTextEditorDialog::TabIndex' of Qt, with
    the 2 names Qt gives in it.
    """

    RichTextIndex = Kee[int](0)
    SourceIndex = Kee[int](1)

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
    Calls Qt's 'QString qdesigner_internal::RichTextEditorDialog::tr(const
    char *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-richtexteditordialog.html#tr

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
    #  QString qdesigner_internal::RichTextEditorDialog::tr(const char *s,
    #      const char *c, int n)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20RichTextEditorDialog2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::RichTextEditorDialog'

  #  A C++ qdesigner_internal::RichTextEditorDialog Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_RichTextEditorDialog'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::RichTextEditorDialog, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_text_edit = Field()
  m_tab_widget = Field()
  m_state = Field()
  m_core = Field()
  m_initialTab = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text_edit.GET
  def _getM_text_edit(self) -> Optional[QTextEdit]:
    """
    Reads Qt's data member 'QTextEdit *
    qdesigner_internal::RichTextEditorDialog::m_text_edit'.
    """
    #  reads the data member QTextEdit *
    #      qdesigner_internal::RichTextEditorDialog::m_text_edit
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal20RichTextEditorDialog11m_text_edit',
    )
    from ..QtWidgets import QTextEdit
    return QTextEdit._cuteAt(address)

  @m_tab_widget.GET
  def _getM_tab_widget(self) -> Optional[QTabWidget]:
    """
    Reads Qt's data member 'QTabWidget *
    qdesigner_internal::RichTextEditorDialog::m_tab_widget'.
    """
    #  reads the data member QTabWidget *
    #      qdesigner_internal::RichTextEditorDialog::m_tab_widget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal20RichTextEditorDialog12m_tab_widge'
        't',
    )
    from ..QtWidgets import QTabWidget
    return QTabWidget._cuteAt(address)

  @m_state.GET
  def _getM_state(self) -> State:
    """
    Reads Qt's data member 'qdesigner_internal::RichTextEditorDialog::State
    qdesigner_internal::RichTextEditorDialog::m_state'.
    """
    #  reads the data member State
    #      qdesigner_internal::RichTextEditorDialog::m_state
    return RichTextEditorDialog.State(self.uglySide.call(
        'ritual_get_18qdesigner_internal20RichTextEditorDialog7m_state',
    ))

  @m_core.GET
  def _getM_core(self) -> Optional[QDesignerFormEditorInterface]:
    """
    Reads Qt's data member 'QDesignerFormEditorInterface *
    qdesigner_internal::RichTextEditorDialog::m_core'.
    """
    #  reads the data member QDesignerFormEditorInterface *
    #      qdesigner_internal::RichTextEditorDialog::m_core
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal20RichTextEditorDialog6m_core',
    )
    from . import QDesignerFormEditorInterface
    return QDesignerFormEditorInterface._cuteAt(address)

  @m_initialTab.GET
  def _getM_initialTab(self) -> int:
    """
    Reads Qt's data member 'int
    qdesigner_internal::RichTextEditorDialog::m_initialTab'.
    """
    #  reads the data member int
    #      qdesigner_internal::RichTextEditorDialog::m_initialTab
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal20RichTextEditorDialog12m_initialTa'
        'b',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *qdesigner_internal::RichTextEditorDialog::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-richtexteditordialog.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *qdesigner_internal::RichTextEditorDialog::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal20RichTextEditorDialog10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload()
  @overload(Qt.TextFormat)
  def text(self, format: Qt.TextFormat = Qt.TextFormat.AutoText) -> str:
    """
    Calls Qt's 'QString
    qdesigner_internal::RichTextEditorDialog::text(Qt::TextFormat format)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-richtexteditordialog.html#text

    Parameters
    ----------

    format : Qt.TextFormat
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TextFormat.AutoText.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString qdesigner_internal::RichTextEditorDialog::text(Qt::TextFormat
    #      format) const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal20RichTextEditorDialog4textEN2Qt10Te'
        'xtFormatE',
        format.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text_edit.SET
  def _setM_text_edit(self, value: QTextEdit) -> None:
    """
    Writes Qt's data member 'QTextEdit *
    qdesigner_internal::RichTextEditorDialog::m_text_edit'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QTextEdit
    if not isinstance(value, (QTextEdit, NoneType)):
      raise TypeException('m_text_edit', value, QTextEdit, NoneType)
    #  writes the data member QTextEdit *
    #      qdesigner_internal::RichTextEditorDialog::m_text_edit
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20RichTextEditorDialog11m_text_edit',
        self._addressOf(value),
    )

  @m_tab_widget.SET
  def _setM_tab_widget(self, value: QTabWidget) -> None:
    """
    Writes Qt's data member 'QTabWidget *
    qdesigner_internal::RichTextEditorDialog::m_tab_widget'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QTabWidget
    if not isinstance(value, (QTabWidget, NoneType)):
      raise TypeException('m_tab_widget', value, QTabWidget, NoneType)
    #  writes the data member QTabWidget *
    #      qdesigner_internal::RichTextEditorDialog::m_tab_widget
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20RichTextEditorDialog12m_tab_widge'
        't',
        self._addressOf(value),
    )

  @m_state.SET
  def _setM_state(self, value: State) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::RichTextEditorDialog::State
    qdesigner_internal::RichTextEditorDialog::m_state'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, RichTextEditorDialog.State):
      raise TypeException('m_state', value, RichTextEditorDialog.State)
    #  writes the data member State
    #      qdesigner_internal::RichTextEditorDialog::m_state
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20RichTextEditorDialog7m_state',
        value.value,
    )

  @m_core.SET
  def _setM_core(self, value: QDesignerFormEditorInterface) -> None:
    """
    Writes Qt's data member 'QDesignerFormEditorInterface *
    qdesigner_internal::RichTextEditorDialog::m_core'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QDesignerFormEditorInterface
    if not isinstance(value, (QDesignerFormEditorInterface, NoneType)):
      raise TypeException(
          'm_core', value, QDesignerFormEditorInterface, NoneType)
    #  writes the data member QDesignerFormEditorInterface *
    #      qdesigner_internal::RichTextEditorDialog::m_core
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20RichTextEditorDialog6m_core',
        self._addressOf(value),
    )

  @m_initialTab.SET
  def _setM_initialTab(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    qdesigner_internal::RichTextEditorDialog::m_initialTab'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_initialTab', value, int)
    #  writes the data member int
    #      qdesigner_internal::RichTextEditorDialog::m_initialTab
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20RichTextEditorDialog12m_initialTa'
        'b',
        value,
    )

  @overload(QFont)
  def setDefaultFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::RichTextEditorDialog::setDefaultFont(const QFont
    &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-richtexteditordialog.html

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void qdesigner_internal::RichTextEditorDialog::setDefaultFont(const
    #      QFont &font)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal20RichTextEditorDialog14setDefaultFon'
        'tERK5QFont',
        self._valueOf(font),
    )

  @overload(str)
  def setText(self, text: str) -> None:
    """
    Calls Qt's 'void qdesigner_internal::RichTextEditorDialog::setText(const
    QString &text)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-richtexteditordialog.html

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::RichTextEditorDialog::setText(const QString
    #      &text)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal20RichTextEditorDialog7setTextERK7QSt'
        'ring',
        text,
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

  @overload(QDesignerFormEditorInterface)
  @overload(NoneType)
  @overload(QDesignerFormEditorInterface, QWidget)
  @overload(QDesignerFormEditorInterface, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      core: Optional[QDesignerFormEditorInterface],
      parent: Optional[QWidget] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::RichTextEditorDialog::RichTextEditorDialog(
    QDesignerFormEditorInterface *core, QWidget *parent)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-richtexteditordialog.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  qdesigner_internal::RichTextEditorDialog::RichTextEditorDialog(
    #      QDesignerFormEditorInterface *core, QWidget *parent)
    self._noteCreation(RichTextEditorDialog, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20RichTextEditorDialogC1EP28QDesigner'
        'FormEditorInterfaceP7QWidget',
        self._addressOf(core), self._addressOf(parent),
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

  def showDialog(self) -> int:
    """
    Calls Qt's 'int qdesigner_internal::RichTextEditorDialog::showDialog()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-richtexteditordialog.html
    """
    #  int qdesigner_internal::RichTextEditorDialog::showDialog()
    return self.uglySide.call(
        'ritual_ZN18qdesigner_internal20RichTextEditorDialog10showDialogEv',
    )

  @overload(int)
  def tabIndexChanged(self, newIndex: int) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::RichTextEditorDialog::tabIndexChanged(int newIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-richtexteditordialog.html

    Parameters
    ----------

    newIndex : int
      Passed on as it is.
    """
    #  void qdesigner_internal::RichTextEditorDialog::tabIndexChanged(int
    #      newIndex)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal20RichTextEditorDialog15tabIndexChang'
        'edEi',
        newIndex,
    )

  def richTextChanged(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::RichTextEditorDialog::richTextChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-richtexteditordialog.html
    """
    #  void qdesigner_internal::RichTextEditorDialog::richTextChanged()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal20RichTextEditorDialog15richTextChang'
        'edEv',
    )

  def sourceChanged(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::RichTextEditorDialog::sourceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-richtexteditordialog.html
    """
    #  void qdesigner_internal::RichTextEditorDialog::sourceChanged()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal20RichTextEditorDialog13sourceChanged'
        'Ev',
    )
