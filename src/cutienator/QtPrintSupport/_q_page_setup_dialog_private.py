"""
QPageSetupDialogPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPrintSupport/6.12.0/QtPrintSupport/private/qpagesetupdialog_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPageSetupDialogPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtWidgets import QDialogPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QPageSetupDialog, QPrinter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPrinter = WAIT['QPrinter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPageSetupDialogPrivate(QDialogPrivate):
  """
  The cute side of Qt's QPageSetupDialogPrivate: a plain Python object
  standing in front of one C++ QPageSetupDialogPrivate.

  It is built on the cute 'QDialogPrivate', as Qt's QPageSetupDialogPrivate
  is built on Qt's QDialogPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPageSetupDialogPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'setPrinter'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QPageSetupDialogPrivate that Python can read are attributes, 4 in all:
  'printer', 'ownsPrinter', 'receiverToDisconnectOnClose',
  'memberToDisconnectOnClose'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPageSetupDialog *QPageSetupDialogPrivate::q_func() const':
    takes in Python what 'QPageSetupDialog
    *QPageSetupDialogPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QObject>
    QPageSetupDialogPrivate::receiverToDisconnectOnClose': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QPageSetupDialogPrivate is created at the first use, not by
    'QPageSetupDialogPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPageSetupDialogPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPageSetupDialogPrivate'

  #  A C++ QPageSetupDialogPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPageSetupDialogPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPageSetupDialogPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  printer = Field()
  ownsPrinter = Field()
  receiverToDisconnectOnClose = Field()
  memberToDisconnectOnClose = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @printer.GET
  def _getPrinter(self) -> Optional[QPrinter]:
    """
    Reads Qt's data member 'QPrinter * QPageSetupDialogPrivate::printer'.
    """
    #  reads the data member QPrinter * QPageSetupDialogPrivate::printer
    address = self.uglySide.call(
        'ritual_get_23QPageSetupDialogPrivate7printer',
    )
    from . import QPrinter
    return QPrinter._cuteAt(address)

  @ownsPrinter.GET
  def _getOwnsPrinter(self) -> bool:
    """
    Reads Qt's data member 'bool QPageSetupDialogPrivate::ownsPrinter'.
    """
    #  reads the data member bool QPageSetupDialogPrivate::ownsPrinter
    return self.uglySide.call(
        'ritual_get_23QPageSetupDialogPrivate11ownsPrinter',
    )

  @receiverToDisconnectOnClose.GET
  def _getReceiverToDisconnectOnClose(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QPageSetupDialogPrivate::receiverToDisconnectOnClose'.
    """
    #  reads the data member QPointer<QObject>
    #      QPageSetupDialogPrivate::receiverToDisconnectOnClose
    address = self.uglySide.call(
        'ritual_get_23QPageSetupDialogPrivate27receiverToDisconnectOnClose',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @memberToDisconnectOnClose.GET
  def _getMemberToDisconnectOnClose(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QPageSetupDialogPrivate::memberToDisconnectOnClose' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPageSetupDialogPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QPageSetupDialogPrivate::memberToDisconnectOnClose
    address = self.uglySide.call(
        'ritual_get_23QPageSetupDialogPrivate25memberToDisconnectOnClose',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @printer.SET
  def _setPrinter(self, value: QPrinter) -> None:
    """
    Writes Qt's data member 'QPrinter * QPageSetupDialogPrivate::printer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPrinter
    if not isinstance(value, (QPrinter, NoneType)):
      raise TypeException('printer', value, QPrinter, NoneType)
    #  writes the data member QPrinter * QPageSetupDialogPrivate::printer
    self.uglySide.call(
        'ritual_set_23QPageSetupDialogPrivate7printer',
        self._addressOf(value),
    )

  @ownsPrinter.SET
  def _setOwnsPrinter(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPageSetupDialogPrivate::ownsPrinter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ownsPrinter', value, bool)
    #  writes the data member bool QPageSetupDialogPrivate::ownsPrinter
    self.uglySide.call(
        'ritual_set_23QPageSetupDialogPrivate11ownsPrinter', value,
    )

  @memberToDisconnectOnClose.SET
  def _setMemberToDisconnectOnClose(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QPageSetupDialogPrivate::memberToDisconnectOnClose'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('memberToDisconnectOnClose', value, QByteArray)
    #  writes the data member QByteArray
    #      QPageSetupDialogPrivate::memberToDisconnectOnClose
    self.uglySide.call(
        'ritual_set_23QPageSetupDialogPrivate25memberToDisconnectOnClose',
        self._valueOf(value),
    )

  @overload(QPrinter)
  @overload(NoneType)
  def setPrinter(self, newPrinter: Optional[QPrinter]) -> None:
    """
    Calls Qt's 'void QPageSetupDialogPrivate::setPrinter(QPrinter
    *newPrinter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpagesetupdialogprivate.html#setPrinter

    Parameters
    ----------

    newPrinter : Optional[QPrinter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPageSetupDialogPrivate::setPrinter(QPrinter *newPrinter)
    self.uglySide.call(
        'ritual_ZN23QPageSetupDialogPrivate10setPrinterEP8QPrinter',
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

  @overload(QPrinter)
  @overload(NoneType)
  def __init__(self, printer: Optional[QPrinter]) -> None:
    """
    Notes what was given, for Qt's
    'QPageSetupDialogPrivate::QPageSetupDialogPrivate(QPrinter *printer)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpagesetupdialogprivate.html

    Parameters
    ----------

    printer : Optional[QPrinter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPageSetupDialogPrivate::QPageSetupDialogPrivate(QPrinter *printer)
    self._noteCreation(QPageSetupDialogPrivate, lambda: Rituals.callFrom(
        'QtPrintSupport', 'ritual_ZN23QPageSetupDialogPrivateC1EP8QPrinter',
        self._addressOf(printer),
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

  def q_func(self) -> Optional[QPageSetupDialog]:
    """
    Calls Qt's 'QPageSetupDialog *QPageSetupDialogPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpagesetupdialogprivate.html#q_func

    Returns
    -------

    Optional[QPageSetupDialog]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPageSetupDialog *QPageSetupDialogPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN23QPageSetupDialogPrivate6q_funcEv',
    )
    from . import QPageSetupDialog
    return QPageSetupDialog._cuteAt(address)
