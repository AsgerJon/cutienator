"""
qdesigner_internal::StyleSheetPropertyEditorDialog binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/stylesheeteditor_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::StyleSheetPropertyEditorDialog to be private:
#  it declares the class in a header it calls private. cutienator does not
#  care. Qt hands objects of the class out all the same, and a class we are
#  handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtWidgets import QWidget
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class StyleSheetPropertyEditorDialog(qdesigner_internal.StyleSheetEditorDialog):
  """
  The cute side of Qt's qdesigner_internal::StyleSheetPropertyEditorDialog: a
  plain Python object standing in front of one C++
  qdesigner_internal::StyleSheetPropertyEditorDialog.

  It is built on the cute 'qdesigner_internal::StyleSheetEditorDialog', as
  Qt's qdesigner_internal::StyleSheetPropertyEditorDialog is built on Qt's
  qdesigner_internal::StyleSheetEditorDialog, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::StyleSheetPropertyEditorDialog
  that has a ritual and that Python can call so far, 3 names in all:
  'metaObject', 'tr', 'applyStyleSheet'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  qdesigner_internal::StyleSheetPropertyEditorDialog that Python can read are
  attributes, 2 in all: 'm_fw', 'm_widget'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    *qdesigner_internal::StyleSheetPropertyEditorDialog::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    qdesigner_internal::StyleSheetPropertyEditorDialog::qt_metacall(
    QMetaObject::Call a0, int a1, void **a2)': one of Qt's own inner
    workings.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 2 not a gap; 1 cannot be called and
  cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ qdesigner_internal::StyleSheetPropertyEditorDialog is created at
    the first use, not by
    'qdesigner_internal::StyleSheetPropertyEditorDialog(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    qdesigner_internal::StyleSheetPropertyEditorDialog.
  - Qt tells when it has removed the C++
    qdesigner_internal::StyleSheetPropertyEditorDialog. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'QString
    qdesigner_internal::StyleSheetPropertyEditorDialog::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheetpropertyeditordialog.html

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
    #  QString qdesigner_internal::StyleSheetPropertyEditorDialog::tr(const
    #      char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal30StyleSheetPropertyEditorDialog2trEP'
        'KcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::StyleSheetPropertyEditorDialog'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  qdesigner_internal::StyleSheetPropertyEditorDialog, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_fw = Field()
  m_widget = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fw.GET
  def _getM_fw(self) -> Optional[QDesignerFormWindowInterface]:
    """
    Reads Qt's data member 'QDesignerFormWindowInterface *
    qdesigner_internal::StyleSheetPropertyEditorDialog::m_fw'.
    """
    #  reads the data member QDesignerFormWindowInterface *
    #      qdesigner_internal::StyleSheetPropertyEditorDialog::m_fw
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal30StyleSheetPropertyEditorDialog4m_'
        'fw',
    )
    from . import QDesignerFormWindowInterface
    return QDesignerFormWindowInterface._cuteAt(address)

  @m_widget.GET
  def _getM_widget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget *
    qdesigner_internal::StyleSheetPropertyEditorDialog::m_widget'.
    """
    #  reads the data member QWidget *
    #      qdesigner_internal::StyleSheetPropertyEditorDialog::m_widget
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal30StyleSheetPropertyEditorDialog8m_'
        'widget',
    )
    return QWidget._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *qdesigner_internal::StyleSheetPropertyEditorDialog::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheetpropertyeditordialog.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *qdesigner_internal::StyleSheetPropertyEditorDialog::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal30StyleSheetPropertyEditorDialog10me'
        'taObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fw.SET
  def _setM_fw(self, value: QDesignerFormWindowInterface) -> None:
    """
    Writes Qt's data member 'QDesignerFormWindowInterface *
    qdesigner_internal::StyleSheetPropertyEditorDialog::m_fw'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QDesignerFormWindowInterface
    if not isinstance(value, (QDesignerFormWindowInterface, NoneType)):
      raise TypeException(
          'm_fw', value, QDesignerFormWindowInterface, NoneType)
    #  writes the data member QDesignerFormWindowInterface *
    #      qdesigner_internal::StyleSheetPropertyEditorDialog::m_fw
    self.uglySide.call(
        'ritual_set_18qdesigner_internal30StyleSheetPropertyEditorDialog4m_'
        'fw',
        self._addressOf(value),
    )

  @m_widget.SET
  def _setM_widget(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget *
    qdesigner_internal::StyleSheetPropertyEditorDialog::m_widget'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('m_widget', value, QWidget, NoneType)
    #  writes the data member QWidget *
    #      qdesigner_internal::StyleSheetPropertyEditorDialog::m_widget
    self.uglySide.call(
        'ritual_set_18qdesigner_internal30StyleSheetPropertyEditorDialog8m_'
        'widget',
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

  @overload(QWidget, QDesignerFormWindowInterface, QWidget)
  @overload(QWidget, QDesignerFormWindowInterface, NoneType)
  @overload(QWidget, NoneType, QWidget)
  @overload(QWidget, NoneType, NoneType)
  @overload(NoneType, QDesignerFormWindowInterface, QWidget)
  @overload(NoneType, QDesignerFormWindowInterface, NoneType)
  @overload(NoneType, NoneType, QWidget)
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      parent: Optional[QWidget],
      fw: Optional[QDesignerFormWindowInterface],
      widget: Optional[QWidget],
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::StyleSheetPropertyEditorDialog::
    StyleSheetPropertyEditorDialog(QWidget *parent,
    QDesignerFormWindowInterface *fw, QWidget *widget)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheetpropertyeditordialog.html

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::StyleSheetPropertyEditorDialog::
    #      StyleSheetPropertyEditorDialog(QWidget *parent,
    #      QDesignerFormWindowInterface *fw, QWidget *widget)
    self._noteCreation(
        StyleSheetPropertyEditorDialog, lambda: Rituals.callFrom(
            'QtDesigner',
            'ritual_ZN18qdesigner_internal30StyleSheetPropertyEditorDialogC'
            '1EP7QWidgetP28QDesignerFormWindowInterfaceS2_',
            self._addressOf(parent), self._addressOf(fw),
            self._addressOf(widget),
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

  def applyStyleSheet(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::StyleSheetPropertyEditorDialog::applyStyleSheet()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-stylesheetpropertyeditordialog.html
    """
    #  void qdesigner_internal::StyleSheetPropertyEditorDialog::
    #      applyStyleSheet()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal30StyleSheetPropertyEditorDialog15app'
        'lyStyleSheetEv',
    )
