"""
QDesktopServices binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qdesktopservices.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject, QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesktopServices(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesktopServices: a plain Python object standing in
  front of one C++ QDesktopServices.

  C++ hands a QDesktopServices around as a copy, so every C++
  QDesktopServices behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDesktopServices that has a ritual and that Python
  can call so far, 3 names in all: 'openUrl', 'setUrlHandler',
  'unsetUrlHandler'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesktopServices::~QDesktopServices()': the destructor: Python
    removes its C++ QDesktopServices by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDesktopServices is created by 'QDesktopServices(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDesktopServices back gives a copy the ritual made
    for Python, in a new cute QDesktopServices.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QUrl)
  def openUrl(url: QUrl) -> bool:
    """
    Calls Qt's 'bool QDesktopServices::openUrl(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qdesktopservices.html#openUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QDesktopServices::openUrl(const QUrl &url)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN16QDesktopServices7openUrlERK4QUrl',
        CuteMixin._valueOf(url),
    )

  @staticmethod
  @overload(str, QObject, str)
  @overload(str, QObject, NoneType)
  @overload(str, NoneType, str)
  @overload(str, NoneType, NoneType)
  def setUrlHandler(
      scheme: str,
      receiver: Optional[QObject],
      method: Optional[str],
  ) -> None:
    """
    Calls Qt's 'void QDesktopServices::setUrlHandler(const QString &scheme,
    QObject *receiver, const char *method)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopservices.html#setUrlHandler

    Parameters
    ----------

    scheme : str
      Passed on as it is: a QString is made of it for the call.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    method : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QDesktopServices::setUrlHandler(const QString &scheme, QObject
    #      *receiver, const char *method)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN16QDesktopServices13setUrlHandlerERK7QStringP7QObjectPKc',
        scheme, CuteMixin._addressOf(receiver), CuteMixin._bytesOf(method),
    )

  @staticmethod
  @overload(str)
  def unsetUrlHandler(scheme: str) -> None:
    """
    Calls Qt's 'void QDesktopServices::unsetUrlHandler(const QString
    &scheme)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopservices.html#unsetUrlHandler

    Parameters
    ----------

    scheme : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDesktopServices::unsetUrlHandler(const QString &scheme)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN16QDesktopServices15unsetUrlHandlerERK7QString',
        scheme,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesktopServices'

  #  Qt's '~QDesktopServices()'. Naming it makes this a value class: Python
  #  owns every C++ QDesktopServices behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QDesktopServicesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDesktopServices:
    """
    Gives a new QDesktopServices made by Qt's copy constructor: a C++
    QDesktopServices of its own, which Python owns, holding what this one
    holds.
    """
    return QDesktopServices(self)

  def __deepcopy__(self, memo: dict) -> QDesktopServices:
    """As '__copy__': C++ copies a QDesktopServices whole."""
    return QDesktopServices(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDesktopServices::QDesktopServices()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopservices.html#QDesktopServices
    """
    #  QDesktopServices::QDesktopServices()
    self._noteCreation(QDesktopServices, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QDesktopServicesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDesktopServices) -> None:
    """
    Calls Qt's 'QDesktopServices::QDesktopServices(const QDesktopServices
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesktopservices.html#QDesktopServices

    Parameters
    ----------

    other : QDesktopServices
      Passed on as a value: Qt reads the C++ QDesktopServices, which stays
      Python's own.
    """
    #  QDesktopServices::QDesktopServices(const QDesktopServices &other)
    self._noteCreation(QDesktopServices, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QDesktopServicesC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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
