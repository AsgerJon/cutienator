"""
QQuickPlatformFileDialog binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickplatformfiledialog_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickPlatformFileDialog to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject
from ..QtGui import QPlatformFileDialogHelper

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QUrl
  from ..QtGui import QWindow
  from . import QQuickFileDialogImpl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPlatformFileDialog(QPlatformFileDialogHelper):
  """
  The cute side of Qt's QQuickPlatformFileDialog: a plain Python object
  standing in front of one C++ QQuickPlatformFileDialog.

  It is built on the cute 'QPlatformFileDialogHelper', as Qt's
  QQuickPlatformFileDialog is built on Qt's QPlatformFileDialogHelper, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPlatformFileDialog that has a ritual and that
  Python can call so far, 15 names in all: 'metaObject', 'tr', 'isValid',
  'defaultNameFilterDisables', 'setDirectory', 'directory', 'selectFile',
  'selectedFiles', 'setFilter', 'selectNameFilter', 'selectedNameFilter',
  'exec', 'show', 'hide', 'dialog'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickPlatformFileDialog that Python
  can read are attributes, 2 in all: 'm_dialog', 'm_pendingNameFilter'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickPlatformFileDialog::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickPlatformFileDialog::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickPlatformFileDialog::~QQuickPlatformFileDialog()': the
    destructor: Python never removes a C++ QQuickPlatformFileDialog.

  What has no ritual
  ------------------

  2 of the 21 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickPlatformFileDialog is created at the first use, not by
    'QQuickPlatformFileDialog(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPlatformFileDialog.
  - Qt tells when it has removed the C++ QQuickPlatformFileDialog. Every call
    on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QQuickPlatformFileDialog::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickplatformfiledialog.html#tr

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
    #  QString QQuickPlatformFileDialog::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuickDialogs2QuickImpl',
        'ritual_ZN24QQuickPlatformFileDialog2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPlatformFileDialog'

  #  A C++ QQuickPlatformFileDialog Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPlatformFileDialog'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPlatformFileDialog, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_dialog = Field()
  m_pendingNameFilter = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dialog.GET
  def _getM_dialog(self) -> Optional[QQuickFileDialogImpl]:
    """
    Reads Qt's data member 'QQuickFileDialogImpl *
    QQuickPlatformFileDialog::m_dialog'.
    """
    #  reads the data member QQuickFileDialogImpl *
    #      QQuickPlatformFileDialog::m_dialog
    address = self.uglySide.call(
        'ritual_get_24QQuickPlatformFileDialog8m_dialog',
    )
    from . import QQuickFileDialogImpl
    return QQuickFileDialogImpl._cuteAt(address)

  @m_pendingNameFilter.GET
  def _getM_pendingNameFilter(self) -> str:
    """
    Reads Qt's data member 'QString
    QQuickPlatformFileDialog::m_pendingNameFilter'.
    """
    #  reads the data member QString
    #      QQuickPlatformFileDialog::m_pendingNameFilter
    return self.uglySide.call(
        'ritual_get_24QQuickPlatformFileDialog19m_pendingNameFilter',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickPlatformFileDialog::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickplatformfiledialog.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickPlatformFileDialog::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickPlatformFileDialog10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQuickPlatformFileDialog::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickplatformfiledialog.html#isValid
    """
    #  bool QQuickPlatformFileDialog::isValid() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickPlatformFileDialog7isValidEv',
    )

  def defaultNameFilterDisables(self) -> bool:
    """
    Calls Qt's 'bool QQuickPlatformFileDialog::defaultNameFilterDisables()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickplatformfiledialog.html
    """
    #  bool QQuickPlatformFileDialog::defaultNameFilterDisables() const
    ritual = (
        'ritual_ZNK24QQuickPlatformFileDialog25defaultNameFilterDisablesEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QQuickPlatformFileDialog25defaultNameFilterDisab'
          'lesEv')
    return self.uglySide.call(ritual)

  def directory(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickPlatformFileDialog::directory() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickplatformfiledialog.html#directory

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickPlatformFileDialog::directory() const
    ritual = 'ritual_ZNK24QQuickPlatformFileDialog9directoryEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK24QQuickPlatformFileDialog9directoryEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def selectedFiles(self) -> QList[QUrl]:
    """
    Calls Qt's 'QList<QUrl> QQuickPlatformFileDialog::selectedFiles() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickplatformfiledialog.html#selectedFiles

    Returns
    -------

    QList[QUrl]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QUrl> QQuickPlatformFileDialog::selectedFiles() const
    ritual = 'ritual_ZNK24QQuickPlatformFileDialog13selectedFilesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK24QQuickPlatformFileDialog13selectedFilesEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QUrl
    return QList[QUrl]._cuteOwning(address)

  def selectedNameFilter(self) -> str:
    """
    Calls Qt's 'QString QQuickPlatformFileDialog::selectedNameFilter()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickplatformfiledialog.html#selectedNameFilter

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickPlatformFileDialog::selectedNameFilter() const
    ritual = 'ritual_ZNK24QQuickPlatformFileDialog18selectedNameFilterEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QQuickPlatformFileDialog18selectedNameFilterEv')
    return self.uglySide.call(ritual)

  def dialog(self) -> Optional[QQuickFileDialogImpl]:
    """
    Calls Qt's 'QQuickFileDialogImpl *QQuickPlatformFileDialog::dialog()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickplatformfiledialog.html#dialog

    Returns
    -------

    Optional[QQuickFileDialogImpl]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickFileDialogImpl *QQuickPlatformFileDialog::dialog() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickPlatformFileDialog6dialogEv',
    )
    from . import QQuickFileDialogImpl
    return QQuickFileDialogImpl._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dialog.SET
  def _setM_dialog(self, value: QQuickFileDialogImpl) -> None:
    """
    Writes Qt's data member 'QQuickFileDialogImpl *
    QQuickPlatformFileDialog::m_dialog'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickFileDialogImpl
    if not isinstance(value, (QQuickFileDialogImpl, NoneType)):
      raise TypeException('m_dialog', value, QQuickFileDialogImpl, NoneType)
    #  writes the data member QQuickFileDialogImpl *
    #      QQuickPlatformFileDialog::m_dialog
    self.uglySide.call(
        'ritual_set_24QQuickPlatformFileDialog8m_dialog',
        self._addressOf(value),
    )

  @m_pendingNameFilter.SET
  def _setM_pendingNameFilter(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickPlatformFileDialog::m_pendingNameFilter'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_pendingNameFilter', value, str)
    #  writes the data member QString
    #      QQuickPlatformFileDialog::m_pendingNameFilter
    self.uglySide.call(
        'ritual_set_24QQuickPlatformFileDialog19m_pendingNameFilter', value,
    )

  @overload(QUrl)
  def setDirectory(self, directory: QUrl) -> None:
    """
    Calls Qt's 'void QQuickPlatformFileDialog::setDirectory(const QUrl
    &directory)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickplatformfiledialog.html#setDirectory

    Parameters
    ----------

    directory : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickPlatformFileDialog::setDirectory(const QUrl &directory)
    ritual = 'ritual_ZN24QQuickPlatformFileDialog12setDirectoryERK4QUrl'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickPlatformFileDialog12setDirectoryERK4QUrl')
    self.uglySide.call(ritual, self._valueOf(directory))

  def setFilter(self) -> None:
    """
    Calls Qt's 'void QQuickPlatformFileDialog::setFilter()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickplatformfiledialog.html#setFilter
    """
    #  void QQuickPlatformFileDialog::setFilter()
    ritual = 'ritual_ZN24QQuickPlatformFileDialog9setFilterEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickPlatformFileDialog9setFilterEv'
    self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickPlatformFileDialog::QQuickPlatformFileDialog(QObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickplatformfiledialog.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickPlatformFileDialog::QQuickPlatformFileDialog(QObject *parent)
    self._noteCreation(QQuickPlatformFileDialog, lambda: Rituals.callFrom(
        'QtQuickDialogs2QuickImpl',
        'ritual_ZN24QQuickPlatformFileDialogC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(QUrl)
  def selectFile(self, file: QUrl) -> None:
    """
    Calls Qt's 'void QQuickPlatformFileDialog::selectFile(const QUrl &file)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickplatformfiledialog.html#selectFile

    Parameters
    ----------

    file : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickPlatformFileDialog::selectFile(const QUrl &file)
    ritual = 'ritual_ZN24QQuickPlatformFileDialog10selectFileERK4QUrl'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickPlatformFileDialog10selectFileERK4QUrl'
    self.uglySide.call(ritual, self._valueOf(file))

  @overload(str)
  def selectNameFilter(self, filter: str) -> None:
    """
    Calls Qt's 'void QQuickPlatformFileDialog::selectNameFilter(const QString
    &filter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickplatformfiledialog.html#selectNameFilter

    Parameters
    ----------

    filter : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickPlatformFileDialog::selectNameFilter(const QString &filter)
    ritual = (
        'ritual_ZN24QQuickPlatformFileDialog16selectNameFilterERK7QString')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickPlatformFileDialog16selectNameFilterERK7QSt'
          'ring')
    self.uglySide.call(ritual, filter)

  def exec(self) -> None:
    """
    Calls Qt's 'void QQuickPlatformFileDialog::exec()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickplatformfiledialog.html#exec
    """
    #  void QQuickPlatformFileDialog::exec()
    ritual = 'ritual_ZN24QQuickPlatformFileDialog4execEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickPlatformFileDialog4execEv'
    self.uglySide.call(ritual)

  @overload(Qt.WindowFlags, Qt.WindowModality, QWindow)
  @overload(Qt.WindowFlags, Qt.WindowModality, NoneType)
  def show(
      self,
      flags: Qt.WindowFlags,
      modality: Qt.WindowModality,
      parent: Optional[QWindow],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickPlatformFileDialog::show(Qt::WindowFlags flags,
    Qt::WindowModality modality, QWindow *parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickplatformfiledialog.html#show

    Parameters
    ----------

    flags : Qt.WindowFlags
      Passed on as its number.

    modality : Qt.WindowModality
      Passed on as its number.

    parent : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickPlatformFileDialog::show(Qt::WindowFlags flags,
    #      Qt::WindowModality modality, QWindow *parent)
    ritual = (
        'ritual_ZN24QQuickPlatformFileDialog4showE6QFlagsIN2Qt10WindowTypeE'
        'ENS1_14WindowModalityEP7QWindow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickPlatformFileDialog4showE6QFlagsIN2Qt10Windo'
          'wTypeEENS1_14WindowModalityEP7QWindow')
    return self.uglySide.call(
        ritual, flags.value, modality.value, self._addressOf(parent),
    )

  def hide(self) -> None:
    """
    Calls Qt's 'void QQuickPlatformFileDialog::hide()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickplatformfiledialog.html#hide
    """
    #  void QQuickPlatformFileDialog::hide()
    ritual = 'ritual_ZN24QQuickPlatformFileDialog4hideEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQuickPlatformFileDialog4hideEv'
    self.uglySide.call(ritual)
