"""
QQuickFolderDialogImplPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickfolderdialogimpl_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickFolderDialogImplPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickFolderDialogImpl, QQuickFolderDialogImplAttached
  from ..QtQuickTemplates2 import QQuickAbstractButton
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickAbstractButton = WAIT['QQuickAbstractButton']
  QQuickFolderDialogImpl = WAIT['QQuickFolderDialogImpl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickFolderDialogImplPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickFolderDialogImplPrivate: a plain Python object
  standing in front of one C++ QQuickFolderDialogImplPrivate.

  What exists
  -----------

  Every function of Qt's QQuickFolderDialogImplPrivate that has a ritual and
  that Python can call so far, 7 names in all: 'q_func', 'get',
  'attachedOrWarn', 'updateEnabled', 'updateSelectedFolder', 'handleAccept',
  'handleClick'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QQuickFolderDialogImplPrivate that Python can read are
  attributes, 5 in all: 'options', 'currentFolder', 'selectedFolder',
  'acceptLabel', 'rejectLabel'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickFolderDialogImpl
    *QQuickFolderDialogImplPrivate::q_func() const': takes in Python what
    'QQuickFolderDialogImpl *QQuickFolderDialogImplPrivate::q_func()' takes.
  - Qt's 'writes the data member QSharedPointer<QFileDialogOptions>
    QQuickFolderDialogImplPrivate::options': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickFolderDialogImplPrivate is created at the first use, not by
    'QQuickFolderDialogImplPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickFolderDialogImplPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickFolderDialogImpl)
  @overload(NoneType)
  def get(
      dialog: Optional[QQuickFolderDialogImpl],
  ) -> Optional[QQuickFolderDialogImplPrivate]:
    """
    Calls Qt's 'QQuickFolderDialogImplPrivate
    *QQuickFolderDialogImplPrivate::get(QQuickFolderDialogImpl *dialog)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfolderdialogimplprivate.html#get

    Parameters
    ----------

    dialog : Optional[QQuickFolderDialogImpl]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickFolderDialogImplPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickFolderDialogImplPrivate
    #      *QQuickFolderDialogImplPrivate::get(QQuickFolderDialogImpl
    #      *dialog)
    address = Rituals.callFrom(
        'QtQuickDialogs2QuickImpl',
        'ritual_ZN29QQuickFolderDialogImplPrivate3getEP22QQuickFolderDialog'
        'Impl',
        CuteMixin._addressOf(dialog),
    )
    return QQuickFolderDialogImplPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickFolderDialogImplPrivate'

  #  A C++ QQuickFolderDialogImplPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickFolderDialogImplPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickFolderDialogImplPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  options = Field()
  currentFolder = Field()
  selectedFolder = Field()
  acceptLabel = Field()
  rejectLabel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @options.GET
  def _getOptions(self) -> Optional[QFileDialogOptions]:
    """
    Reads Qt's data member 'QSharedPointer<QFileDialogOptions>
    QQuickFolderDialogImplPrivate::options'.
    """
    #  reads the data member QSharedPointer<QFileDialogOptions>
    #      QQuickFolderDialogImplPrivate::options
    address = self.uglySide.call(
        'ritual_get_29QQuickFolderDialogImplPrivate7options',
    )
    from ..QtGui import QFileDialogOptions
    return QFileDialogOptions._cuteShared(
        address,
        'QtQuickDialogs2QuickImpl',
        'QQuickFolderDialogImplPrivate__qsp_QFileDialogOptions')

  @currentFolder.GET
  def _getCurrentFolder(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    QQuickFolderDialogImplPrivate::currentFolder' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickFolderDialogImplPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl
    #      QQuickFolderDialogImplPrivate::currentFolder
    address = self.uglySide.call(
        'ritual_get_29QQuickFolderDialogImplPrivate13currentFolder',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @selectedFolder.GET
  def _getSelectedFolder(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    QQuickFolderDialogImplPrivate::selectedFolder' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickFolderDialogImplPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl
    #      QQuickFolderDialogImplPrivate::selectedFolder
    address = self.uglySide.call(
        'ritual_get_29QQuickFolderDialogImplPrivate14selectedFolder',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @acceptLabel.GET
  def _getAcceptLabel(self) -> str:
    """
    Reads Qt's data member 'QString
    QQuickFolderDialogImplPrivate::acceptLabel'.
    """
    #  reads the data member QString
    #      QQuickFolderDialogImplPrivate::acceptLabel
    return self.uglySide.call(
        'ritual_get_29QQuickFolderDialogImplPrivate11acceptLabel',
    )

  @rejectLabel.GET
  def _getRejectLabel(self) -> str:
    """
    Reads Qt's data member 'QString
    QQuickFolderDialogImplPrivate::rejectLabel'.
    """
    #  reads the data member QString
    #      QQuickFolderDialogImplPrivate::rejectLabel
    return self.uglySide.call(
        'ritual_get_29QQuickFolderDialogImplPrivate11rejectLabel',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentFolder.SET
  def _setCurrentFolder(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QQuickFolderDialogImplPrivate::currentFolder'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('currentFolder', value, QUrl)
    #  writes the data member QUrl
    #      QQuickFolderDialogImplPrivate::currentFolder
    self.uglySide.call(
        'ritual_set_29QQuickFolderDialogImplPrivate13currentFolder',
        self._valueOf(value),
    )

  @selectedFolder.SET
  def _setSelectedFolder(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QQuickFolderDialogImplPrivate::selectedFolder'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('selectedFolder', value, QUrl)
    #  writes the data member QUrl
    #      QQuickFolderDialogImplPrivate::selectedFolder
    self.uglySide.call(
        'ritual_set_29QQuickFolderDialogImplPrivate14selectedFolder',
        self._valueOf(value),
    )

  @acceptLabel.SET
  def _setAcceptLabel(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickFolderDialogImplPrivate::acceptLabel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('acceptLabel', value, str)
    #  writes the data member QString
    #      QQuickFolderDialogImplPrivate::acceptLabel
    self.uglySide.call(
        'ritual_set_29QQuickFolderDialogImplPrivate11acceptLabel', value,
    )

  @rejectLabel.SET
  def _setRejectLabel(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickFolderDialogImplPrivate::rejectLabel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('rejectLabel', value, str)
    #  writes the data member QString
    #      QQuickFolderDialogImplPrivate::rejectLabel
    self.uglySide.call(
        'ritual_set_29QQuickFolderDialogImplPrivate11rejectLabel', value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickFolderDialogImplPrivate::QQuickFolderDialogImplPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfolderdialogimplprivate.html
    """
    #  QQuickFolderDialogImplPrivate::QQuickFolderDialogImplPrivate()
    self._noteCreation(
        QQuickFolderDialogImplPrivate, lambda: Rituals.callFrom(
            'QtQuickDialogs2QuickImpl',
            'ritual_ZN29QQuickFolderDialogImplPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickFolderDialogImpl]:
    """
    Calls Qt's 'QQuickFolderDialogImpl
    *QQuickFolderDialogImplPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfolderdialogimplprivate.html#q_func

    Returns
    -------

    Optional[QQuickFolderDialogImpl]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickFolderDialogImpl *QQuickFolderDialogImplPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN29QQuickFolderDialogImplPrivate6q_funcEv',
    )
    from . import QQuickFolderDialogImpl
    return QQuickFolderDialogImpl._cuteAt(address)

  def attachedOrWarn(self) -> Optional[QQuickFolderDialogImplAttached]:
    """
    Calls Qt's 'QQuickFolderDialogImplAttached
    *QQuickFolderDialogImplPrivate::attachedOrWarn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfolderdialogimplprivate.html#attachedOrWarn

    Returns
    -------

    Optional[QQuickFolderDialogImplAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickFolderDialogImplAttached
    #      *QQuickFolderDialogImplPrivate::attachedOrWarn()
    address = self.uglySide.call(
        'ritual_ZN29QQuickFolderDialogImplPrivate14attachedOrWarnEv',
    )
    from . import QQuickFolderDialogImplAttached
    return QQuickFolderDialogImplAttached._cuteAt(address)

  def updateEnabled(self) -> None:
    """
    Calls Qt's 'void QQuickFolderDialogImplPrivate::updateEnabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfolderdialogimplprivate.html#updateEnabled
    """
    #  void QQuickFolderDialogImplPrivate::updateEnabled()
    self.uglySide.call(
        'ritual_ZN29QQuickFolderDialogImplPrivate13updateEnabledEv',
    )

  @overload(str)
  def updateSelectedFolder(self, oldFolderPath: str) -> None:
    """
    Calls Qt's 'void
    QQuickFolderDialogImplPrivate::updateSelectedFolder(const QString
    &oldFolderPath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfolderdialogimplprivate.html

    Parameters
    ----------

    oldFolderPath : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickFolderDialogImplPrivate::updateSelectedFolder(const QString
    #      &oldFolderPath)
    self.uglySide.call(
        'ritual_ZN29QQuickFolderDialogImplPrivate20updateSelectedFolderERK7'
        'QString',
        oldFolderPath,
    )

  def handleAccept(self) -> None:
    """
    Calls Qt's 'void QQuickFolderDialogImplPrivate::handleAccept()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfolderdialogimplprivate.html#handleAccept
    """
    #  void QQuickFolderDialogImplPrivate::handleAccept()
    ritual = 'ritual_ZN29QQuickFolderDialogImplPrivate12handleAcceptEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN29QQuickFolderDialogImplPrivate12handleAcceptEv'
    self.uglySide.call(ritual)

  @overload(QQuickAbstractButton)
  @overload(NoneType)
  def handleClick(self, button: Optional[QQuickAbstractButton]) -> None:
    """
    Calls Qt's 'void
    QQuickFolderDialogImplPrivate::handleClick(QQuickAbstractButton
    *button)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfolderdialogimplprivate.html#handleClick

    Parameters
    ----------

    button : Optional[QQuickAbstractButton]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickFolderDialogImplPrivate::handleClick(QQuickAbstractButton
    #      *button)
    ritual = (
        'ritual_ZN29QQuickFolderDialogImplPrivate11handleClickEP20QQuickAbs'
        'tractButton')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QQuickFolderDialogImplPrivate11handleClickEP20QQu'
          'ickAbstractButton')
    self.uglySide.call(ritual, self._addressOf(button))
