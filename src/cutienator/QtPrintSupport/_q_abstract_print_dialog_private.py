"""
QAbstractPrintDialogPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPrintSupport/6.12.0/QtPrintSupport/private/qabstractprintdialog_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QAbstractPrintDialogPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtWidgets import QDialogPrivate
from . import QAbstractPrintDialog

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QWidget
  from . import QPrinter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPrinter = WAIT['QPrinter']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractPrintDialogPrivate(QDialogPrivate):
  """
  The cute side of Qt's QAbstractPrintDialogPrivate: a plain Python object
  standing in front of one C++ QAbstractPrintDialogPrivate.

  It is built on the cute 'QDialogPrivate', as Qt's
  QAbstractPrintDialogPrivate is built on Qt's QDialogPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractPrintDialogPrivate that has a ritual and
  that Python can call so far, 3 names in all: 'q_func', 'setTabs',
  'setPrinter'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QAbstractPrintDialogPrivate that Python can read are
  attributes, 8 in all: 'printer', 'pd', 'receiverToDisconnectOnClose',
  'memberToDisconnectOnClose', 'options', 'minPage', 'maxPage',
  'ownsPrinter'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractPrintDialog *QAbstractPrintDialogPrivate::q_func()
    const': takes in Python what 'QAbstractPrintDialog
    *QAbstractPrintDialogPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QObject>
    QAbstractPrintDialogPrivate::receiverToDisconnectOnClose': a data member
    of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QAbstractPrintDialogPrivate is created at the first use, not by
    'QAbstractPrintDialogPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractPrintDialogPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractPrintDialogPrivate'

  #  A C++ QAbstractPrintDialogPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractPrintDialogPrivate'

  #  The functions Qt calls itself that QAbstractPrintDialogPrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'setTabs': (
          ('_ZN27QAbstractPrintDialogPrivate7setTabsERK5QListIP7QWidgetE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list', 'QList|QtWidgets:QWidget'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractPrintDialogPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  printer = Field()
  pd = Field()
  receiverToDisconnectOnClose = Field()
  memberToDisconnectOnClose = Field()
  options = Field()
  minPage = Field()
  maxPage = Field()
  ownsPrinter = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @printer.GET
  def _getPrinter(self) -> Optional[QPrinter]:
    """
    Reads Qt's data member 'QPrinter * QAbstractPrintDialogPrivate::printer'.
    """
    #  reads the data member QPrinter * QAbstractPrintDialogPrivate::printer
    address = self.uglySide.call(
        'ritual_get_27QAbstractPrintDialogPrivate7printer',
    )
    from . import QPrinter
    return QPrinter._cuteAt(address)

  @pd.GET
  def _getPd(self) -> Optional[QPrinterPrivate]:
    """
    Reads Qt's data member 'QPrinterPrivate *
    QAbstractPrintDialogPrivate::pd'.
    """
    #  reads the data member QPrinterPrivate *
    #      QAbstractPrintDialogPrivate::pd
    address = self.uglySide.call(
        'ritual_get_27QAbstractPrintDialogPrivate2pd',
    )
    from . import QPrinterPrivate
    return QPrinterPrivate._cuteAt(address)

  @receiverToDisconnectOnClose.GET
  def _getReceiverToDisconnectOnClose(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QAbstractPrintDialogPrivate::receiverToDisconnectOnClose'.
    """
    #  reads the data member QPointer<QObject>
    #      QAbstractPrintDialogPrivate::receiverToDisconnectOnClose
    address = self.uglySide.call(
        'ritual_get_27QAbstractPrintDialogPrivate27receiverToDisconnectOnCl'
        'ose',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @memberToDisconnectOnClose.GET
  def _getMemberToDisconnectOnClose(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QAbstractPrintDialogPrivate::memberToDisconnectOnClose' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QAbstractPrintDialogPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QAbstractPrintDialogPrivate::memberToDisconnectOnClose
    address = self.uglySide.call(
        'ritual_get_27QAbstractPrintDialogPrivate25memberToDisconnectOnClos'
        'e',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @options.GET
  def _getOptions(self) -> QAbstractPrintDialog.PrintDialogOptions:
    """
    Reads Qt's data member 'QAbstractPrintDialog::PrintDialogOptions
    QAbstractPrintDialogPrivate::options'.
    """
    #  reads the data member QAbstractPrintDialog::PrintDialogOptions
    #      QAbstractPrintDialogPrivate::options
    return QAbstractPrintDialog.PrintDialogOptions(self.uglySide.call(
        'ritual_get_27QAbstractPrintDialogPrivate7options',
    ))

  @minPage.GET
  def _getMinPage(self) -> int:
    """
    Reads Qt's data member 'int QAbstractPrintDialogPrivate::minPage'.
    """
    #  reads the data member int QAbstractPrintDialogPrivate::minPage
    return self.uglySide.call(
        'ritual_get_27QAbstractPrintDialogPrivate7minPage',
    )

  @maxPage.GET
  def _getMaxPage(self) -> int:
    """
    Reads Qt's data member 'int QAbstractPrintDialogPrivate::maxPage'.
    """
    #  reads the data member int QAbstractPrintDialogPrivate::maxPage
    return self.uglySide.call(
        'ritual_get_27QAbstractPrintDialogPrivate7maxPage',
    )

  @ownsPrinter.GET
  def _getOwnsPrinter(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractPrintDialogPrivate::ownsPrinter'.
    """
    #  reads the data member bool QAbstractPrintDialogPrivate::ownsPrinter
    return self.uglySide.call(
        'ritual_get_27QAbstractPrintDialogPrivate11ownsPrinter',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @printer.SET
  def _setPrinter(self, value: QPrinter) -> None:
    """
    Writes Qt's data member 'QPrinter *
    QAbstractPrintDialogPrivate::printer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QPrinter
    if not isinstance(value, (QPrinter, NoneType)):
      raise TypeException('printer', value, QPrinter, NoneType)
    #  writes the data member QPrinter * QAbstractPrintDialogPrivate::printer
    self.uglySide.call(
        'ritual_set_27QAbstractPrintDialogPrivate7printer',
        self._addressOf(value),
    )

  @pd.SET
  def _setPd(self, value: QPrinterPrivate) -> None:
    """
    Writes Qt's data member 'QPrinterPrivate *
    QAbstractPrintDialogPrivate::pd'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPrinterPrivate
    if not isinstance(value, (QPrinterPrivate, NoneType)):
      raise TypeException('pd', value, QPrinterPrivate, NoneType)
    #  writes the data member QPrinterPrivate *
    #      QAbstractPrintDialogPrivate::pd
    self.uglySide.call(
        'ritual_set_27QAbstractPrintDialogPrivate2pd',
        self._addressOf(value),
    )

  @memberToDisconnectOnClose.SET
  def _setMemberToDisconnectOnClose(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QAbstractPrintDialogPrivate::memberToDisconnectOnClose'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('memberToDisconnectOnClose', value, QByteArray)
    #  writes the data member QByteArray
    #      QAbstractPrintDialogPrivate::memberToDisconnectOnClose
    self.uglySide.call(
        'ritual_set_27QAbstractPrintDialogPrivate25memberToDisconnectOnClos'
        'e',
        self._valueOf(value),
    )

  @options.SET
  def _setOptions(
      self,
      value: QAbstractPrintDialog.PrintDialogOptions,
  ) -> None:
    """
    Writes Qt's data member 'QAbstractPrintDialog::PrintDialogOptions
    QAbstractPrintDialogPrivate::options'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractPrintDialog.PrintDialogOptions):
      raise TypeException(
          'options', value, QAbstractPrintDialog.PrintDialogOptions)
    #  writes the data member QAbstractPrintDialog::PrintDialogOptions
    #      QAbstractPrintDialogPrivate::options
    self.uglySide.call(
        'ritual_set_27QAbstractPrintDialogPrivate7options', value.value,
    )

  @minPage.SET
  def _setMinPage(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractPrintDialogPrivate::minPage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minPage', value, int)
    #  writes the data member int QAbstractPrintDialogPrivate::minPage
    self.uglySide.call(
        'ritual_set_27QAbstractPrintDialogPrivate7minPage', value,
    )

  @maxPage.SET
  def _setMaxPage(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractPrintDialogPrivate::maxPage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxPage', value, int)
    #  writes the data member int QAbstractPrintDialogPrivate::maxPage
    self.uglySide.call(
        'ritual_set_27QAbstractPrintDialogPrivate7maxPage', value,
    )

  @ownsPrinter.SET
  def _setOwnsPrinter(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractPrintDialogPrivate::ownsPrinter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ownsPrinter', value, bool)
    #  writes the data member bool QAbstractPrintDialogPrivate::ownsPrinter
    self.uglySide.call(
        'ritual_set_27QAbstractPrintDialogPrivate11ownsPrinter', value,
    )

  @overload(QList[QWidget])
  def setTabs(self, tabWidgets: QList[QWidget]) -> None:
    """
    Calls Qt's 'void QAbstractPrintDialogPrivate::setTabs(const QList<QWidget
    *> &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprintdialogprivate.html#setTabs

    Parameters
    ----------

    tabWidgets : QList[QWidget]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QAbstractPrintDialogPrivate::setTabs(const QList<QWidget *> &a0)
    ritual = (
        'ritual_ZN27QAbstractPrintDialogPrivate7setTabsERK5QListIP7QWidgetE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QAbstractPrintDialogPrivate7setTabsERK5QListIP7QW'
          'idgetE')
    self.uglySide.call(ritual, self._valueOf(tabWidgets))

  @overload(QPrinter)
  @overload(NoneType)
  def setPrinter(self, newPrinter: Optional[QPrinter]) -> None:
    """
    Calls Qt's 'void QAbstractPrintDialogPrivate::setPrinter(QPrinter
    *newPrinter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprintdialogprivate.html#setPrinter

    Parameters
    ----------

    newPrinter : Optional[QPrinter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractPrintDialogPrivate::setPrinter(QPrinter *newPrinter)
    self.uglySide.call(
        'ritual_ZN27QAbstractPrintDialogPrivate10setPrinterEP8QPrinter',
        self._addressOf(newPrinter),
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
    'QAbstractPrintDialogPrivate::QAbstractPrintDialogPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprintdialogprivate.html
    """
    #  QAbstractPrintDialogPrivate::QAbstractPrintDialogPrivate()
    self._noteCreation(QAbstractPrintDialogPrivate, lambda: Rituals.callFrom(
        'QtPrintSupport', 'ritual_ZN27QAbstractPrintDialogPrivateC1Ev',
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

  def q_func(self) -> Optional[QAbstractPrintDialog]:
    """
    Calls Qt's 'QAbstractPrintDialog *QAbstractPrintDialogPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprintdialogprivate.html#q_func

    Returns
    -------

    Optional[QAbstractPrintDialog]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractPrintDialog *QAbstractPrintDialogPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QAbstractPrintDialogPrivate6q_funcEv',
    )
    return QAbstractPrintDialog._cuteAt(address)
