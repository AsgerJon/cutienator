"""
qdesigner_internal::SignalSlotDialog binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/signalslotdialog_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::SignalSlotDialog to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject, QStringList
from ..QtWidgets import QDialog, QWidget
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QMetaObject
  from . import QDesignerDialogGuiInterface, QDesignerFormEditorInterface
  from . import QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerDialogGuiInterface = WAIT['QDesignerDialogGuiInterface']
  QDesignerFormEditorInterface = WAIT['QDesignerFormEditorInterface']
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SignalSlotDialog(QDialog):
  """
  The cute side of Qt's qdesigner_internal::SignalSlotDialog: a plain Python
  object standing in front of one C++ qdesigner_internal::SignalSlotDialog.

  It is built on the cute 'QDialog', as Qt's
  qdesigner_internal::SignalSlotDialog is built on Qt's QDialog, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::SignalSlotDialog that has a
  ritual and that Python can call so far, 9 names in all: 'metaObject', 'tr',
  'showDialog', 'editMetaDataBase', 'editPromotedClass',
  'fakeMethodsFromMetaDataBase', 'fakeMethodsToMetaDataBase',
  'existingMethodsFromMemberSheet', 'slotCheckSignature'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  qdesigner_internal::SignalSlotDialog that Python can read are attributes, 5
  in all: 'm_focusMode', 'm_ui', 'm_dialogGui', 'm_slotPanel',
  'm_signalPanel'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *qdesigner_internal::SignalSlotDialog::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    qdesigner_internal::SignalSlotDialog::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'qdesigner_internal::SignalSlotDialog::~SignalSlotDialog()': the
    destructor: Python never removes a C++
    qdesigner_internal::SignalSlotDialog.
  - Qt's 'writes the data member ::Ui::SignalSlotDialogClass *
    qdesigner_internal::SignalSlotDialog::m_ui': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ qdesigner_internal::SignalSlotDialog is created at the first use,
    not by 'qdesigner_internal::SignalSlotDialog(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::SignalSlotDialog.
  - Qt tells when it has removed the C++
    qdesigner_internal::SignalSlotDialog. Every call on the cute object, and
    every use of it as an argument, then raises 'RuntimeError', and nothing
    reaches C++.
  """

  #  The enums Qt writes inside qdesigner_internal::SignalSlotDialog, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class FocusMode(CuteNum):
    """
    The enum 'qdesigner_internal::SignalSlotDialog::FocusMode' of Qt, with
    the 2 names Qt gives in it.
    """

    FocusSlots = Kee[int](0)
    FocusSignals = Kee[int](1)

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
    Calls Qt's 'QString qdesigner_internal::SignalSlotDialog::tr(const char
    *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialog.html#tr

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
    #  QString qdesigner_internal::SignalSlotDialog::tr(const char *s, const
    #      char *c, int n)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal16SignalSlotDialog2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QDesignerFormWindowInterface, QObject)
  @overload(QDesignerFormWindowInterface, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  @overload(QDesignerFormWindowInterface, QObject, QWidget)
  @overload(QDesignerFormWindowInterface, QObject, NoneType)
  @overload(QDesignerFormWindowInterface, NoneType, QWidget)
  @overload(QDesignerFormWindowInterface, NoneType, NoneType)
  @overload(NoneType, QObject, QWidget)
  @overload(NoneType, QObject, NoneType)
  @overload(NoneType, NoneType, QWidget)
  @overload(NoneType, NoneType, NoneType)
  @overload(QDesignerFormWindowInterface, QObject, QWidget, FocusMode)
  @overload(QDesignerFormWindowInterface, QObject, NoneType, FocusMode)
  @overload(QDesignerFormWindowInterface, NoneType, QWidget, FocusMode)
  @overload(QDesignerFormWindowInterface, NoneType, NoneType, FocusMode)
  @overload(NoneType, QObject, QWidget, FocusMode)
  @overload(NoneType, QObject, NoneType, FocusMode)
  @overload(NoneType, NoneType, QWidget, FocusMode)
  @overload(NoneType, NoneType, NoneType, FocusMode)
  def editMetaDataBase(
      fw: Optional[QDesignerFormWindowInterface],
      object: Optional[QObject],
      parent: Optional[QWidget] = None,
      m: FocusMode = FocusMode.FocusSlots,
  ) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::SignalSlotDialog::editMetaDataBase(
    QDesignerFormWindowInterface *fw, QObject *object, QWidget *parent,
    FocusMode m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialog.html

    Parameters
    ----------

    fw : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    m : FocusMode
      Passed on as its number. May be left out, as in Qt: it is then
      FocusMode.FocusSlots.
    """
    #  bool qdesigner_internal::SignalSlotDialog::editMetaDataBase(
    #      QDesignerFormWindowInterface *fw, QObject *object, QWidget
    #      *parent, FocusMode m)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal16SignalSlotDialog16editMetaDataBaseE'
        'P28QDesignerFormWindowInterfaceP7QObjectP7QWidgetNS0_9FocusModeE',
        CuteMixin._addressOf(fw), CuteMixin._addressOf(object, 'QObject'),
        CuteMixin._addressOf(parent), m.value,
    )

  @staticmethod
  @overload(QDesignerFormEditorInterface, str)
  @overload(NoneType, str)
  @overload(QDesignerFormEditorInterface, str, QWidget)
  @overload(QDesignerFormEditorInterface, str, NoneType)
  @overload(NoneType, str, QWidget)
  @overload(NoneType, str, NoneType)
  @overload(QDesignerFormEditorInterface, str, QWidget, FocusMode)
  @overload(QDesignerFormEditorInterface, str, NoneType, FocusMode)
  @overload(NoneType, str, QWidget, FocusMode)
  @overload(NoneType, str, NoneType, FocusMode)
  def editPromotedClass(
      core: Optional[QDesignerFormEditorInterface],
      promotedClassName: str,
      parent: Optional[QWidget] = None,
      m: FocusMode = FocusMode.FocusSlots,
  ) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::SignalSlotDialog::editPromotedClass(
    QDesignerFormEditorInterface *core, const QString &promotedClassName,
    QWidget *parent, FocusMode m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialog.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    promotedClassName : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    m : FocusMode
      Passed on as its number. May be left out, as in Qt: it is then
      FocusMode.FocusSlots.
    """
    #  bool qdesigner_internal::SignalSlotDialog::editPromotedClass(
    #      QDesignerFormEditorInterface *core, const QString
    #      &promotedClassName, QWidget *parent, FocusMode m)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal16SignalSlotDialog17editPromotedClass'
        'EP28QDesignerFormEditorInterfaceRK7QStringP7QWidgetNS0_9FocusModeE',
        CuteMixin._addressOf(core), promotedClassName,
        CuteMixin._addressOf(parent), m.value,
    )

  @staticmethod
  @overload(QDesignerFormEditorInterface, QObject)
  @overload(QDesignerFormEditorInterface, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  @overload(QDesignerFormEditorInterface, QObject, QWidget)
  @overload(QDesignerFormEditorInterface, QObject, NoneType)
  @overload(QDesignerFormEditorInterface, NoneType, QWidget)
  @overload(QDesignerFormEditorInterface, NoneType, NoneType)
  @overload(NoneType, QObject, QWidget)
  @overload(NoneType, QObject, NoneType)
  @overload(NoneType, NoneType, QWidget)
  @overload(NoneType, NoneType, NoneType)
  @overload(QDesignerFormEditorInterface, QObject, QWidget, FocusMode)
  @overload(QDesignerFormEditorInterface, QObject, NoneType, FocusMode)
  @overload(QDesignerFormEditorInterface, NoneType, QWidget, FocusMode)
  @overload(QDesignerFormEditorInterface, NoneType, NoneType, FocusMode)
  @overload(NoneType, QObject, QWidget, FocusMode)
  @overload(NoneType, QObject, NoneType, FocusMode)
  @overload(NoneType, NoneType, QWidget, FocusMode)
  @overload(NoneType, NoneType, NoneType, FocusMode)
  def editPromotedClass(
      core: Optional[QDesignerFormEditorInterface],
      baseObject: Optional[QObject],
      parent: Optional[QWidget] = None,
      m: FocusMode = FocusMode.FocusSlots,
  ) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::SignalSlotDialog::editPromotedClass(
    QDesignerFormEditorInterface *core, QObject *baseObject, QWidget *parent,
    FocusMode m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialog.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    baseObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    m : FocusMode
      Passed on as its number. May be left out, as in Qt: it is then
      FocusMode.FocusSlots.
    """
    #  bool qdesigner_internal::SignalSlotDialog::editPromotedClass(
    #      QDesignerFormEditorInterface *core, QObject *baseObject, QWidget
    #      *parent, FocusMode m)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal16SignalSlotDialog17editPromotedClass'
        'EP28QDesignerFormEditorInterfaceP7QObjectP7QWidgetNS0_9FocusModeE',
        CuteMixin._addressOf(core), CuteMixin._addressOf(baseObject,
        'QObject'), CuteMixin._addressOf(parent), m.value,
    )

  @staticmethod
  @overload(QDesignerFormEditorInterface, str, QObject, QWidget, FocusMode)
  @overload(QDesignerFormEditorInterface, str, QObject, NoneType, FocusMode)
  @overload(QDesignerFormEditorInterface, str, NoneType, QWidget, FocusMode)
  @overload(QDesignerFormEditorInterface, str, NoneType, NoneType, FocusMode)
  @overload(NoneType, str, QObject, QWidget, FocusMode)
  @overload(NoneType, str, QObject, NoneType, FocusMode)
  @overload(NoneType, str, NoneType, QWidget, FocusMode)
  @overload(NoneType, str, NoneType, NoneType, FocusMode)
  def editPromotedClass(
      core: Optional[QDesignerFormEditorInterface],
      promotedClassName: str,
      baseObject: Optional[QObject],
      parent: Optional[QWidget],
      m: FocusMode,
  ) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::SignalSlotDialog::editPromotedClass(
    QDesignerFormEditorInterface *core, const QString &promotedClassName,
    QObject *baseObject, QWidget *parent, FocusMode m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialog.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    promotedClassName : str
      Passed on as it is: a QString is made of it for the call.

    baseObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    m : FocusMode
      Passed on as its number.
    """
    #  bool qdesigner_internal::SignalSlotDialog::editPromotedClass(
    #      QDesignerFormEditorInterface *core, const QString
    #      &promotedClassName, QObject *baseObject, QWidget *parent,
    #      FocusMode m)
    return Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal16SignalSlotDialog17editPromotedClass'
        'EP28QDesignerFormEditorInterfaceRK7QStringP7QObjectP7QWidgetNS0_9F'
        'ocusModeE',
        CuteMixin._addressOf(core), promotedClassName,
        CuteMixin._addressOf(baseObject, 'QObject'),
        CuteMixin._addressOf(parent), m.value,
    )

  @staticmethod
  @overload(QDesignerFormEditorInterface, QObject, QStringList, QStringList)
  @overload(QDesignerFormEditorInterface, NoneType, QStringList, QStringList)
  @overload(NoneType, QObject, QStringList, QStringList)
  @overload(NoneType, NoneType, QStringList, QStringList)
  def fakeMethodsFromMetaDataBase(
      core: Optional[QDesignerFormEditorInterface],
      o: Optional[QObject],
      slotList: QStringList,
      signalList: QStringList,
  ) -> Tuple[QStringList, QStringList]:
    """
    Calls Qt's 'void
    qdesigner_internal::SignalSlotDialog::fakeMethodsFromMetaDataBase(
    QDesignerFormEditorInterface *core, QObject *o, QStringList &slotList,
    QStringList &signalList)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialog.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slotList : QStringList
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    signalList : QStringList
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    Tuple[QStringList, QStringList]
      What Qt left in 'slotList' and 'signalList', in that order.
    """
    #  void
    #      qdesigner_internal::SignalSlotDialog::fakeMethodsFromMetaDataBase(
    #      QDesignerFormEditorInterface *core, QObject *o, QStringList
    #      &slotList, QStringList &signalList)
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal16SignalSlotDialog27fakeMethodsFromMe'
        'taDataBaseEP28QDesignerFormEditorInterfaceP7QObjectR5QListI7QStrin'
        'gES8_',
        CuteMixin._addressOf(core), CuteMixin._addressOf(o, 'QObject'),
        CuteMixin._valueOf(slotList), CuteMixin._valueOf(signalList),
    )
    return slotList, signalList

  @staticmethod
  @overload(QDesignerFormEditorInterface, QObject, QStringList, QStringList)
  @overload(QDesignerFormEditorInterface, NoneType, QStringList, QStringList)
  @overload(NoneType, QObject, QStringList, QStringList)
  @overload(NoneType, NoneType, QStringList, QStringList)
  def fakeMethodsToMetaDataBase(
      core: Optional[QDesignerFormEditorInterface],
      o: Optional[QObject],
      slotList: QStringList,
      signalList: QStringList,
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::SignalSlotDialog::fakeMethodsToMetaDataBase(
    QDesignerFormEditorInterface *core, QObject *o, const QStringList
    &slotList, const QStringList &signalList)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialog.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slotList : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    signalList : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void qdesigner_internal::SignalSlotDialog::fakeMethodsToMetaDataBase(
    #      QDesignerFormEditorInterface *core, QObject *o, const QStringList
    #      &slotList, const QStringList &signalList)
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal16SignalSlotDialog25fakeMethodsToMeta'
        'DataBaseEP28QDesignerFormEditorInterfaceP7QObjectRK5QListI7QString'
        'ES9_',
        CuteMixin._addressOf(core), CuteMixin._addressOf(o, 'QObject'),
        CuteMixin._valueOf(slotList), CuteMixin._valueOf(signalList),
    )

  @staticmethod
  @overload(QDesignerFormEditorInterface, QObject, QStringList, QStringList)
  @overload(QDesignerFormEditorInterface, NoneType, QStringList, QStringList)
  @overload(NoneType, QObject, QStringList, QStringList)
  @overload(NoneType, NoneType, QStringList, QStringList)
  def existingMethodsFromMemberSheet(
      core: Optional[QDesignerFormEditorInterface],
      o: Optional[QObject],
      slotList: QStringList,
      signalList: QStringList,
  ) -> Tuple[QStringList, QStringList]:
    """
    Calls Qt's 'void
    qdesigner_internal::SignalSlotDialog::existingMethodsFromMemberSheet(
    QDesignerFormEditorInterface *core, QObject *o, QStringList &slotList,
    QStringList &signalList)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialog.html

    Parameters
    ----------

    core : Optional[QDesignerFormEditorInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slotList : QStringList
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    signalList : QStringList
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    Tuple[QStringList, QStringList]
      What Qt left in 'slotList' and 'signalList', in that order.
    """
    #  void qdesigner_internal::SignalSlotDialog::
    #      existingMethodsFromMemberSheet(QDesignerFormEditorInterface *core,
    #      QObject *o, QStringList &slotList, QStringList &signalList)
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal16SignalSlotDialog30existingMethodsFr'
        'omMemberSheetEP28QDesignerFormEditorInterfaceP7QObjectR5QListI7QSt'
        'ringES8_',
        CuteMixin._addressOf(core), CuteMixin._addressOf(o, 'QObject'),
        CuteMixin._valueOf(slotList), CuteMixin._valueOf(signalList),
    )
    return slotList, signalList

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::SignalSlotDialog'

  #  A C++ qdesigner_internal::SignalSlotDialog Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_SignalSlotDialog'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::SignalSlotDialog, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_focusMode = Field()
  m_ui = Field()
  m_dialogGui = Field()
  m_slotPanel = Field()
  m_signalPanel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_focusMode.GET
  def _getM_focusMode(self) -> FocusMode:
    """
    Reads Qt's data member 'qdesigner_internal::SignalSlotDialog::FocusMode
    qdesigner_internal::SignalSlotDialog::m_focusMode'.
    """
    #  reads the data member const FocusMode
    #      qdesigner_internal::SignalSlotDialog::m_focusMode
    return SignalSlotDialog.FocusMode(self.uglySide.call(
        'ritual_get_18qdesigner_internal16SignalSlotDialog11m_focusMode',
    ))

  @m_ui.GET
  def _getM_ui(self) -> Optional[int]:
    """
    Reads Qt's data member '::Ui::SignalSlotDialogClass *
    qdesigner_internal::SignalSlotDialog::m_ui'.
    """
    #  reads the data member ::Ui::SignalSlotDialogClass *
    #      qdesigner_internal::SignalSlotDialog::m_ui
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16SignalSlotDialog4m_ui',
    )

  @m_dialogGui.GET
  def _getM_dialogGui(self) -> Optional[QDesignerDialogGuiInterface]:
    """
    Reads Qt's data member 'QDesignerDialogGuiInterface *
    qdesigner_internal::SignalSlotDialog::m_dialogGui'.
    """
    #  reads the data member QDesignerDialogGuiInterface *
    #      qdesigner_internal::SignalSlotDialog::m_dialogGui
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16SignalSlotDialog11m_dialogGui',
    )
    from . import QDesignerDialogGuiInterface
    return QDesignerDialogGuiInterface._cuteAt(address)

  @m_slotPanel.GET
  def _getM_slotPanel(self) -> Optional[qdesigner_internal.SignaturePanel]:
    """
    Reads Qt's data member 'qdesigner_internal::SignaturePanel *
    qdesigner_internal::SignalSlotDialog::m_slotPanel'.
    """
    #  reads the data member SignaturePanel *
    #      qdesigner_internal::SignalSlotDialog::m_slotPanel
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16SignalSlotDialog11m_slotPanel',
    )
    return qdesigner_internal.SignaturePanel._cuteAt(address)

  @m_signalPanel.GET
  def _getM_signalPanel(self) -> Optional[qdesigner_internal.SignaturePanel]:
    """
    Reads Qt's data member 'qdesigner_internal::SignaturePanel *
    qdesigner_internal::SignalSlotDialog::m_signalPanel'.
    """
    #  reads the data member SignaturePanel *
    #      qdesigner_internal::SignalSlotDialog::m_signalPanel
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16SignalSlotDialog13m_signalPanel',
    )
    return qdesigner_internal.SignaturePanel._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *qdesigner_internal::SignalSlotDialog::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialog.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *qdesigner_internal::SignalSlotDialog::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal16SignalSlotDialog10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dialogGui.SET
  def _setM_dialogGui(self, value: QDesignerDialogGuiInterface) -> None:
    """
    Writes Qt's data member 'QDesignerDialogGuiInterface *
    qdesigner_internal::SignalSlotDialog::m_dialogGui'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QDesignerDialogGuiInterface
    if not isinstance(value, (QDesignerDialogGuiInterface, NoneType)):
      raise TypeException(
          'm_dialogGui', value, QDesignerDialogGuiInterface, NoneType)
    #  writes the data member QDesignerDialogGuiInterface *
    #      qdesigner_internal::SignalSlotDialog::m_dialogGui
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16SignalSlotDialog11m_dialogGui',
        self._addressOf(value),
    )

  @m_slotPanel.SET
  def _setM_slotPanel(
      self,
      value: qdesigner_internal.SignaturePanel,
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::SignaturePanel *
    qdesigner_internal::SignalSlotDialog::m_slotPanel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (qdesigner_internal.SignaturePanel, NoneType)):
      raise TypeException(
          'm_slotPanel', value, qdesigner_internal.SignaturePanel, NoneType)
    #  writes the data member SignaturePanel *
    #      qdesigner_internal::SignalSlotDialog::m_slotPanel
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16SignalSlotDialog11m_slotPanel',
        self._addressOf(value),
    )

  @m_signalPanel.SET
  def _setM_signalPanel(
      self,
      value: qdesigner_internal.SignaturePanel,
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::SignaturePanel *
    qdesigner_internal::SignalSlotDialog::m_signalPanel'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (qdesigner_internal.SignaturePanel, NoneType)):
      raise TypeException(
          'm_signalPanel', value, qdesigner_internal.SignaturePanel, NoneType)
    #  writes the data member SignaturePanel *
    #      qdesigner_internal::SignalSlotDialog::m_signalPanel
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16SignalSlotDialog13m_signalPanel',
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

  @overload(QDesignerDialogGuiInterface)
  @overload(NoneType)
  @overload(QDesignerDialogGuiInterface, QWidget)
  @overload(QDesignerDialogGuiInterface, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  @overload(QDesignerDialogGuiInterface, QWidget, FocusMode)
  @overload(QDesignerDialogGuiInterface, NoneType, FocusMode)
  @overload(NoneType, QWidget, FocusMode)
  @overload(NoneType, NoneType, FocusMode)
  def __init__(
      self,
      dialogGui: Optional[QDesignerDialogGuiInterface],
      parent: Optional[QWidget] = None,
      m: FocusMode = FocusMode.FocusSlots,
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::SignalSlotDialog::SignalSlotDialog(
    QDesignerDialogGuiInterface *dialogGui, QWidget *parent, FocusMode m)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialog.html

    Parameters
    ----------

    dialogGui : Optional[QDesignerDialogGuiInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    m : FocusMode
      Passed on as its number. May be left out, as in Qt: it is then
      FocusMode.FocusSlots.
    """
    #  qdesigner_internal::SignalSlotDialog::SignalSlotDialog(
    #      QDesignerDialogGuiInterface *dialogGui, QWidget *parent, FocusMode
    #      m)
    self._noteCreation(SignalSlotDialog, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal16SignalSlotDialogC1EP27QDesignerDial'
        'ogGuiInterfaceP7QWidgetNS0_9FocusModeE',
        self._addressOf(dialogGui), self._addressOf(parent), m.value,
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

  @overload(
      WAIT['qdesigner_internal.SignalSlotDialogData'],
      WAIT['qdesigner_internal.SignalSlotDialogData'],
  )
  def showDialog(
      self,
      slotData: qdesigner_internal.SignalSlotDialogData,
      signalData: qdesigner_internal.SignalSlotDialogData,
  ) -> QDialog.DialogCode:
    """
    Calls Qt's 'DialogCode
    qdesigner_internal::SignalSlotDialog::showDialog(SignalSlotDialogData
    &slotData, SignalSlotDialogData &signalData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialog.html

    Parameters
    ----------

    slotData : qdesigner_internal.SignalSlotDialogData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    signalData : qdesigner_internal.SignalSlotDialogData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QDialog.DialogCode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDialog.DialogCode(number)' gives.
    """
    #  DialogCode qdesigner_internal::SignalSlotDialog::showDialog(
    #      SignalSlotDialogData &slotData, SignalSlotDialogData &signalData)
    return QDialog.DialogCode(self.uglySide.call(
        'ritual_ZN18qdesigner_internal16SignalSlotDialog10showDialogERNS_20'
        'SignalSlotDialogDataES2_',
        self._addressOf(slotData), self._addressOf(signalData),
    ))

  @overload(str)
  def slotCheckSignature(self, signature: str) -> bool:
    """
    Calls Qt's 'void
    qdesigner_internal::SignalSlotDialog::slotCheckSignature(const QString
    &signature, bool *ok)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialog.html

    Parameters
    ----------

    signature : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    bool
      What Qt left in 'ok', in that order.
    """
    #  void qdesigner_internal::SignalSlotDialog::slotCheckSignature(const
    #      QString &signature, bool *ok)
    ok = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal16SignalSlotDialog18slotCheckSignatur'
        'eERK7QStringPb',
        signature, ctypes.addressof(ok),
    )
    return ok.value
