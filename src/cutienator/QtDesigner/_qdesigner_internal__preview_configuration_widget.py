"""
qdesigner_internal::PreviewConfigurationWidget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/previewconfigurationwidget_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means qdesigner_internal::PreviewConfigurationWidget to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtWidgets import QGroupBox, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QDesignerFormEditorInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormEditorInterface = WAIT['QDesignerFormEditorInterface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PreviewConfigurationWidget(QGroupBox):
  """
  The cute side of Qt's qdesigner_internal::PreviewConfigurationWidget: a
  plain Python object standing in front of one C++
  qdesigner_internal::PreviewConfigurationWidget.

  It is built on the cute 'QGroupBox', as Qt's
  qdesigner_internal::PreviewConfigurationWidget is built on Qt's QGroupBox,
  and has everything that class has.

  C++ hands a qdesigner_internal::PreviewConfigurationWidget around as a
  copy, so every C++ qdesigner_internal::PreviewConfigurationWidget behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::PreviewConfigurationWidget that
  has a ritual and that Python can call so far, 6 names in all: 'metaObject',
  'tr', 'saveState', 'slotEditAppStyleSheet', 'slotDeleteSkinEntry',
  'slotSkinChanged'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    *qdesigner_internal::PreviewConfigurationWidget::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int qdesigner_internal::PreviewConfigurationWidget::qt_metacall(
    QMetaObject::Call a0, int a1, void **a2)': one of Qt's own inner
    workings.
  - Qt's 'qdesigner_internal::PreviewConfigurationWidget::
    ~PreviewConfigurationWidget()': the destructor: Python removes its C++
    qdesigner_internal::PreviewConfigurationWidget by it, and has no other
    use for it.

  What has no ritual
  ------------------

  3 of the 14 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ qdesigner_internal::PreviewConfigurationWidget is created at the
    first use, not by 'qdesigner_internal::PreviewConfigurationWidget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qdesigner_internal::PreviewConfigurationWidget back
    gives a copy the ritual made for Python, in a new cute
    qdesigner_internal::PreviewConfigurationWidget.
  - Qt tells when it has removed the C++
    qdesigner_internal::PreviewConfigurationWidget. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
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
    qdesigner_internal::PreviewConfigurationWidget::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-previewconfigurationwidget.html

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
    #  QString qdesigner_internal::PreviewConfigurationWidget::tr(const char
    #      *s, const char *c, int n)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal26PreviewConfigurationWidget2trEPKcS2'
        '_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::PreviewConfigurationWidget'

  #  A C++ qdesigner_internal::PreviewConfigurationWidget Python makes is of
  #  a Cute++ class, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_PreviewConfigurationWidget'

  #  Qt's '~qdesigner_internal::PreviewConfigurationWidget()'. Naming it
  #  makes this a value class: Python owns every C++
  #  qdesigner_internal::PreviewConfigurationWidget behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN18qdesigner_internal26PreviewConfigurationWidgetD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *qdesigner_internal::PreviewConfigurationWidget::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-previewconfigurationwidget.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *qdesigner_internal::PreviewConfigurationWidget::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal26PreviewConfigurationWidget10metaOb'
        'jectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PreviewConfigurationWidget:
    """
    Gives a new qdesigner_internal::PreviewConfigurationWidget made by Qt's
    copy constructor: a C++ qdesigner_internal::PreviewConfigurationWidget of
    its own, which Python owns, holding what this one holds.
    """
    return PreviewConfigurationWidget(self)

  def __deepcopy__(self, memo: dict) -> PreviewConfigurationWidget:
    """As '__copy__': C++ copies a qdesigner_internal::PreviewConfigurationWidget whole."""
    return PreviewConfigurationWidget(self)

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
    'qdesigner_internal::PreviewConfigurationWidget::
    PreviewConfigurationWidget(QDesignerFormEditorInterface *core, QWidget
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-previewconfigurationwidget.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  qdesigner_internal::PreviewConfigurationWidget::
    #      PreviewConfigurationWidget(QDesignerFormEditorInterface *core,
    #      QWidget *parent)
    self._noteCreation(PreviewConfigurationWidget, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal26PreviewConfigurationWidgetC1EP28QDe'
        'signerFormEditorInterfaceP7QWidget',
        self._addressOf(core), self._addressOf(parent),
    ))

  @overload(THIS)
  def __init__(self, other: PreviewConfigurationWidget) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::PreviewConfigurationWidget::
    PreviewConfigurationWidget(const PreviewConfigurationWidget &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-previewconfigurationwidget.html

    Parameters
    ----------

    other : PreviewConfigurationWidget
      Passed on as a value: Qt reads the C++
      qdesigner_internal::PreviewConfigurationWidget, which stays Python's
      own.
    """
    #  qdesigner_internal::PreviewConfigurationWidget::
    #      PreviewConfigurationWidget(const PreviewConfigurationWidget
    #      &other)
    self._noteCreation(PreviewConfigurationWidget, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal26PreviewConfigurationWidgetC1ERKS0_',
        self._valueOf(other),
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

  def saveState(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::PreviewConfigurationWidget::saveState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-previewconfigurationwidget.html
    """
    #  void qdesigner_internal::PreviewConfigurationWidget::saveState()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal26PreviewConfigurationWidget9saveStat'
        'eEv',
    )

  def slotEditAppStyleSheet(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::PreviewConfigurationWidget::slotEditAppStyleSheet()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-previewconfigurationwidget.html
    """
    #  void qdesigner_internal::PreviewConfigurationWidget::
    #      slotEditAppStyleSheet()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal26PreviewConfigurationWidget21slotEdi'
        'tAppStyleSheetEv',
    )

  def slotDeleteSkinEntry(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::PreviewConfigurationWidget::slotDeleteSkinEntry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-previewconfigurationwidget.html
    """
    #  void qdesigner_internal::PreviewConfigurationWidget::
    #      slotDeleteSkinEntry()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal26PreviewConfigurationWidget19slotDel'
        'eteSkinEntryEv',
    )

  @overload(int)
  def slotSkinChanged(self, index: int) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::PreviewConfigurationWidget::slotSkinChanged(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-previewconfigurationwidget.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void qdesigner_internal::PreviewConfigurationWidget::slotSkinChanged(
    #      int a0)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal26PreviewConfigurationWidget15slotSki'
        'nChangedEi',
        index,
    )
