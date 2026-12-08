"""
QWebEngineHistoryItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebenginehistory_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineHistoryItemPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebEngineHistoryItemPrivate(QSharedData):
  """
  The cute side of Qt's QWebEngineHistoryItemPrivate: a plain Python object
  standing in front of one C++ QWebEngineHistoryItemPrivate.

  It is built on the cute 'QSharedData', as Qt's QWebEngineHistoryItemPrivate
  is built on Qt's QSharedData, and has everything that class has.

  C++ hands a QWebEngineHistoryItemPrivate around as a copy, so every C++
  QWebEngineHistoryItemPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QWebEngineHistoryItemPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QWebEngineHistoryItemPrivate that Python can read are attributes, 2 in all:
  'client', 'index'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebEngineHistoryItemPrivate::~QWebEngineHistoryItemPrivate()': the
    destructor: Python removes its C++ QWebEngineHistoryItemPrivate by it,
    and has no other use for it.
  - Qt's 'writes the data member QtWebEngineCore::WebContentsAdapterClient *
    QWebEngineHistoryItemPrivate::client': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QWebEngineHistoryItemPrivate is created at the first use, not by
    'QWebEngineHistoryItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineHistoryItemPrivate back gives a copy the
    ritual made for Python, in a new cute QWebEngineHistoryItemPrivate.
  - Each name of Qt's QWebEngineHistoryItemPrivate that has no cute function
    yet, 'adapter', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineHistoryItemPrivate'

  #  Qt's '~QWebEngineHistoryItemPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QWebEngineHistoryItemPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QWebEngineHistoryItemPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEngineHistoryItemPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  client = Field()
  index = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @client.GET
  def _getClient(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtWebEngineCore::WebContentsAdapterClient *
    QWebEngineHistoryItemPrivate::client'.
    """
    #  reads the data member QtWebEngineCore::WebContentsAdapterClient *
    #      QWebEngineHistoryItemPrivate::client
    return self.uglySide.call(
        'ritual_get_28QWebEngineHistoryItemPrivate6client',
    )

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int QWebEngineHistoryItemPrivate::index'.
    """
    #  reads the data member int QWebEngineHistoryItemPrivate::index
    return self.uglySide.call(
        'ritual_get_28QWebEngineHistoryItemPrivate5index',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWebEngineHistoryItemPrivate::index'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int QWebEngineHistoryItemPrivate::index
    self.uglySide.call(
        'ritual_set_28QWebEngineHistoryItemPrivate5index', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebEngineHistoryItemPrivate:
    """
    Gives a new QWebEngineHistoryItemPrivate made by Qt's copy constructor: a
    C++ QWebEngineHistoryItemPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QWebEngineHistoryItemPrivate(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineHistoryItemPrivate:
    """As '__copy__': C++ copies a QWebEngineHistoryItemPrivate whole."""
    return QWebEngineHistoryItemPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QWebEngineHistoryItemPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineHistoryItemPrivate::QWebEngineHistoryItemPrivate(const
    QWebEngineHistoryItemPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginehistoryitemprivate.html

    Parameters
    ----------

    other : QWebEngineHistoryItemPrivate
      Passed on as a value: Qt reads the C++ QWebEngineHistoryItemPrivate,
      which stays Python's own.
    """
    #  QWebEngineHistoryItemPrivate::QWebEngineHistoryItemPrivate(const
    #      QWebEngineHistoryItemPrivate &other)
    self._noteCreation(
        QWebEngineHistoryItemPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN28QWebEngineHistoryItemPrivateC1ERKS_',
            self._valueOf(other),
        ))

  @overload()
  @overload(int)
  @overload(NoneType)
  @overload(int, int)
  @overload(NoneType, int)
  def __init__(self, client: Optional[int] = None, index: int = 0) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineHistoryItemPrivate::QWebEngineHistoryItemPrivate(
    QtWebEngineCore::WebContentsAdapterClient *client, int index)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginehistoryitemprivate.html

    Parameters
    ----------

    client : Optional[int]
      The address of a 'QtWebEngineCore::WebContentsAdapterClient', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address. May be left out, as in Qt: it is then None.

    index : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QWebEngineHistoryItemPrivate::QWebEngineHistoryItemPrivate(
    #      QtWebEngineCore::WebContentsAdapterClient *client, int index)
    self._noteCreation(
        QWebEngineHistoryItemPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN28QWebEngineHistoryItemPrivateC1EPN15QtWebEngineCore2'
            '4WebContentsAdapterClientEi',
            client, index,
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

  @staticmethod
  def adapter(*__, **_) -> Never:
    """
    Qt's 'QtWebEngineCore::WebContentsAdapter
    *QWebEngineHistoryItemPrivate::adapter() const': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    member access into incomplete type
    'QtWebEngineCore::WebContentsAdapterClient'.
    """
    raise NotImplementedError(
        "'QWebEngineHistoryItemPrivate.adapter' has no cute function yet. "
        "Qt's 'QtWebEngineCore::WebContentsAdapter "
        "*QWebEngineHistoryItemPrivate::adapter() const': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: member access into incomplete type "
        "'QtWebEngineCore::WebContentsAdapterClient'.")
