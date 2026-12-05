"""
QDialog binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qdialog.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QObject
from . import QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QMetaObject, QSize
  from ..QtGui import QCloseEvent, QContextMenuEvent, QKeyEvent, QResizeEvent
  from ..QtGui import QShowEvent
  from . import QDialogPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCloseEvent = WAIT['QCloseEvent']
  QContextMenuEvent = WAIT['QContextMenuEvent']
  QDialogPrivate = WAIT['QDialogPrivate']
  QEvent = WAIT['QEvent']
  QKeyEvent = WAIT['QKeyEvent']
  QResizeEvent = WAIT['QResizeEvent']
  QShowEvent = WAIT['QShowEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDialog(QWidget):
  """
  The cute side of Qt's QDialog: a plain Python object standing in front of
  one C++ QDialog.

  It is built on the cute 'QWidget', as Qt's QDialog is built on Qt's
  QWidget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDialog that has a ritual and that Python can call
  so far, 26 names in all: 'metaObject', 'tr', 'result', 'setVisible',
  'sizeHint', 'minimumSizeHint', 'setSizeGripEnabled', 'isSizeGripEnabled',
  'setModal', 'setResult', 'finished', 'accepted', 'rejected', 'open',
  'exec', 'done', 'accept', 'reject', 'keyPressEvent', 'closeEvent',
  'showEvent', 'resizeEvent', 'contextMenuEvent', 'eventFilter',
  'adjustPosition', 'd_func'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDialog::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QDialog::qt_metacall(QMetaObject::Call a0, int a1, void **a2)':
    one of Qt's own inner workings.
  - Qt's 'QDialog::~QDialog()': the destructor: Python never removes a C++
    QDialog.
  - Qt's 'const QDialogPrivate *QDialog::d_func() const': takes in Python
    what 'QDialogPrivate *QDialog::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 36 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QDialog is created at the first use, not by 'QDialog(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDialog.
  - Qt tells when it has removed the C++ QDialog. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The enums Qt writes inside QDialog, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class DialogCode(CuteNum):
    """
    The enum 'QDialog::DialogCode' of Qt, with the 2 names Qt gives in it.
    """

    Rejected = Kee[int](0)
    Accepted = Kee[int](1)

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
    Calls Qt's 'QString QDialog::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#tr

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
    #  QString QDialog::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN7QDialog2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDialog'
  #  The signals Qt declares in QDialog, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('finished', 'accepted', 'rejected')

  #  A C++ QDialog Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDialog'

  #  The functions Qt calls itself that QDialog is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'open': (
          ('_ZN7QDialog4openEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'exec': (
          ('_ZN7QDialog4execEv',
           ('int', 'number', ''),
           ()),
      ),
      'done': (
          ('_ZN7QDialog4doneEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'accept': (
          ('_ZN7QDialog6acceptEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'reject': (
          ('_ZN7QDialog6rejectEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QDialog::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDialog::metaObject() const
    address = self.uglySide.call('ritual_ZNK7QDialog10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def result(self) -> int:
    """
    Calls Qt's 'int QDialog::result() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#result
    """
    #  int QDialog::result() const
    return self.uglySide.call('ritual_ZNK7QDialog6resultEv')

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QDialog::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QDialog::sizeHint() const
    ritual = 'ritual_ZNK7QDialog8sizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK7QDialog8sizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def minimumSizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QDialog::minimumSizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#minimumSizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QDialog::minimumSizeHint() const
    ritual = 'ritual_ZNK7QDialog15minimumSizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK7QDialog15minimumSizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def isSizeGripEnabled(self) -> bool:
    """
    Calls Qt's 'bool QDialog::isSizeGripEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#isSizeGripEnabled
    """
    #  bool QDialog::isSizeGripEnabled() const
    return self.uglySide.call('ritual_ZNK7QDialog17isSizeGripEnabledEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QDialog::setVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QDialog::setVisible(bool visible)
    ritual = 'ritual_ZN7QDialog10setVisibleEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QDialog10setVisibleEb'
    self.uglySide.call(ritual, visible)

  @overload(bool)
  def setSizeGripEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QDialog::setSizeGripEnabled(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#setSizeGripEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QDialog::setSizeGripEnabled(bool a0)
    self.uglySide.call('ritual_ZN7QDialog18setSizeGripEnabledEb', enabled)

  @overload(bool)
  def setModal(self, modal: bool) -> None:
    """
    Calls Qt's 'void QDialog::setModal(bool modal)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#setModal

    Parameters
    ----------

    modal : bool
      Passed on as it is.
    """
    #  void QDialog::setModal(bool modal)
    self.uglySide.call('ritual_ZN7QDialog8setModalEb', modal)

  @overload(int)
  def setResult(self, r: int) -> None:
    """
    Calls Qt's 'void QDialog::setResult(int r)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#setResult

    Parameters
    ----------

    r : int
      Passed on as it is.
    """
    #  void QDialog::setResult(int r)
    self.uglySide.call('ritual_ZN7QDialog9setResultEi', r)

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
  @overload(QWidget, Qt.WindowFlags)
  @overload(NoneType, Qt.WindowFlags)
  def __init__(
      self,
      parent: Optional[QWidget] = None,
      f: Qt.WindowFlags = Qt.WindowFlags(),
  ) -> None:
    """
    Notes what was given, for Qt's 'QDialog::QDialog(QWidget *parent,
    Qt::WindowFlags f)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#QDialog

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    f : Qt.WindowFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.WindowFlags().
    """
    #  QDialog::QDialog(QWidget *parent, Qt::WindowFlags f)
    self._noteCreation(QDialog, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN7QDialogC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE',
        self._addressOf(parent), f.value,
    ))

  @overload(QDialogPrivate, QWidget)
  @overload(QDialogPrivate, NoneType)
  @overload(QDialogPrivate, QWidget, Qt.WindowFlags)
  @overload(QDialogPrivate, NoneType, Qt.WindowFlags)
  def __init__(
      self,
      dd: QDialogPrivate,
      parent: Optional[QWidget],
      f: Qt.WindowFlags = Qt.WindowFlags(),
  ) -> None:
    """
    Notes what was given, for Qt's 'QDialog::QDialog(QDialogPrivate &a0,
    QWidget *parent, Qt::WindowFlags f)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#QDialog

    Parameters
    ----------

    dd : QDialogPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    f : Qt.WindowFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.WindowFlags().
    """
    #  QDialog::QDialog(QDialogPrivate &a0, QWidget *parent, Qt::WindowFlags
    #      f)
    self._noteCreation(QDialog, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN7QDialogC1ER14QDialogPrivateP7QWidget6QFlagsIN2Qt10Window'
        'TypeEE',
        self._addressOf(dd), self._addressOf(parent), f.value,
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

  @overload(int)
  def finished(self, result: int) -> None:
    """
    Calls Qt's 'void QDialog::finished(int result)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#finished

    Parameters
    ----------

    result : int
      Passed on as it is.
    """
    #  void QDialog::finished(int result)
    self.uglySide.call('ritual_ZN7QDialog8finishedEi', result)

  def accepted(self) -> None:
    """
    Calls Qt's 'void QDialog::accepted()'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#accepted
    """
    #  void QDialog::accepted()
    self.uglySide.call('ritual_ZN7QDialog8acceptedEv')

  def rejected(self) -> None:
    """
    Calls Qt's 'void QDialog::rejected()'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#rejected
    """
    #  void QDialog::rejected()
    self.uglySide.call('ritual_ZN7QDialog8rejectedEv')

  def open(self) -> None:
    """
    Calls Qt's 'void QDialog::open()'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#open
    """
    #  void QDialog::open()
    ritual = 'ritual_ZN7QDialog4openEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QDialog4openEv'
    self.uglySide.call(ritual)

  def exec(self) -> int:
    """
    Calls Qt's 'int QDialog::exec()'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#exec
    """
    #  int QDialog::exec()
    ritual = 'ritual_ZN7QDialog4execEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QDialog4execEv'
    return self.uglySide.call(ritual)

  @overload(int)
  def done(self, r: int) -> None:
    """
    Calls Qt's 'void QDialog::done(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#done

    Parameters
    ----------

    r : int
      Passed on as it is.
    """
    #  void QDialog::done(int a0)
    ritual = 'ritual_ZN7QDialog4doneEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QDialog4doneEi'
    self.uglySide.call(ritual, r)

  def accept(self) -> None:
    """
    Calls Qt's 'void QDialog::accept()'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#accept
    """
    #  void QDialog::accept()
    ritual = 'ritual_ZN7QDialog6acceptEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QDialog6acceptEv'
    self.uglySide.call(ritual)

  def reject(self) -> None:
    """
    Calls Qt's 'void QDialog::reject()'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#reject
    """
    #  void QDialog::reject()
    ritual = 'ritual_ZN7QDialog6rejectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QDialog6rejectEv'
    self.uglySide.call(ritual)

  @overload(QKeyEvent)
  @overload(NoneType)
  def keyPressEvent(self, e: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QDialog::keyPressEvent(QKeyEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#keyPressEvent

    Parameters
    ----------

    e : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDialog::keyPressEvent(QKeyEvent *a0)
    ritual = 'ritual_ZN7QDialog13keyPressEventEP9QKeyEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QDialog13keyPressEventEP9QKeyEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QCloseEvent)
  @overload(NoneType)
  def closeEvent(self, e: Optional[QCloseEvent]) -> None:
    """
    Calls Qt's 'void QDialog::closeEvent(QCloseEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#closeEvent

    Parameters
    ----------

    e : Optional[QCloseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDialog::closeEvent(QCloseEvent *a0)
    ritual = 'ritual_ZN7QDialog10closeEventEP11QCloseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QDialog10closeEventEP11QCloseEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QShowEvent)
  @overload(NoneType)
  def showEvent(self, event: Optional[QShowEvent]) -> None:
    """
    Calls Qt's 'void QDialog::showEvent(QShowEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#showEvent

    Parameters
    ----------

    event : Optional[QShowEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDialog::showEvent(QShowEvent *a0)
    ritual = 'ritual_ZN7QDialog9showEventEP10QShowEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QDialog9showEventEP10QShowEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QResizeEvent)
  @overload(NoneType)
  def resizeEvent(self, a0: Optional[QResizeEvent]) -> None:
    """
    Calls Qt's 'void QDialog::resizeEvent(QResizeEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#resizeEvent

    Parameters
    ----------

    a0 : Optional[QResizeEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDialog::resizeEvent(QResizeEvent *a0)
    ritual = 'ritual_ZN7QDialog11resizeEventEP12QResizeEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QDialog11resizeEventEP12QResizeEvent'
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QContextMenuEvent)
  @overload(NoneType)
  def contextMenuEvent(self, e: Optional[QContextMenuEvent]) -> None:
    """
    Calls Qt's 'void QDialog::contextMenuEvent(QContextMenuEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#contextMenuEvent

    Parameters
    ----------

    e : Optional[QContextMenuEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDialog::contextMenuEvent(QContextMenuEvent *a0)
    ritual = 'ritual_ZN7QDialog16contextMenuEventEP17QContextMenuEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QDialog16contextMenuEventEP17QContextMenuEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def eventFilter(self, o: Optional[QObject], e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QDialog::eventFilter(QObject *a0, QEvent *a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#eventFilter

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QDialog::eventFilter(QObject *a0, QEvent *a1)
    ritual = 'ritual_ZN7QDialog11eventFilterEP7QObjectP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QDialog11eventFilterEP7QObjectP6QEvent'
    return self.uglySide.call(
        ritual, self._addressOf(o, 'QObject'), self._addressOf(e),
    )

  @overload(QWidget)
  @overload(NoneType)
  def adjustPosition(self, w: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QDialog::adjustPosition(QWidget *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#adjustPosition

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDialog::adjustPosition(QWidget *a0)
    self.uglySide.call(
        'ritual_ZN7QDialog14adjustPositionEP7QWidget', self._addressOf(w),
    )

  def d_func(self) -> Optional[QDialogPrivate]:
    """
    Calls Qt's 'QDialogPrivate *QDialog::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qdialog.html#d_func

    Returns
    -------

    Optional[QDialogPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDialogPrivate *QDialog::d_func()
    address = self.uglySide.call('ritual_ZN7QDialog6d_funcEv')
    from . import QDialogPrivate
    return QDialogPrivate._cuteAt(address)
