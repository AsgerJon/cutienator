"""
QWebEngineDesktopMediaRequestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebenginedesktopmediarequest_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineDesktopMediaRequestPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QWebEngineDesktopMediaRequestPrivate(QSharedData):
  """
  The cute side of Qt's QWebEngineDesktopMediaRequestPrivate: a plain Python
  object standing in front of one C++ QWebEngineDesktopMediaRequestPrivate.

  It is built on the cute 'QSharedData', as Qt's
  QWebEngineDesktopMediaRequestPrivate is built on Qt's QSharedData, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QWebEngineDesktopMediaRequestPrivate yet. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QWebEngineDesktopMediaRequestPrivate
  that Python can read are attributes, 1 in all: 'didSelectOrCancel'; see the
  section 'NAMESPACE'.

  What has no ritual
  ------------------

  5 of the 5 functions Qt declares: 5 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QWebEngineDesktopMediaRequestPrivate is created at the first use,
    not by 'QWebEngineDesktopMediaRequestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebEngineDesktopMediaRequestPrivate.
  - Each name of Qt's QWebEngineDesktopMediaRequestPrivate that has no cute
    function yet, '__init__', 'cancel', 'selectScreen', 'selectWindow', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineDesktopMediaRequestPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEngineDesktopMediaRequestPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  didSelectOrCancel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @didSelectOrCancel.GET
  def _getDidSelectOrCancel(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineDesktopMediaRequestPrivate::didSelectOrCancel'.
    """
    #  reads the data member bool
    #      QWebEngineDesktopMediaRequestPrivate::didSelectOrCancel
    return self.uglySide.call(
        'ritual_get_36QWebEngineDesktopMediaRequestPrivate17didSelectOrCanc'
        'el',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @didSelectOrCancel.SET
  def _setDidSelectOrCancel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebEngineDesktopMediaRequestPrivate::didSelectOrCancel'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('didSelectOrCancel', value, bool)
    #  writes the data member bool
    #      QWebEngineDesktopMediaRequestPrivate::didSelectOrCancel
    self.uglySide.call(
        'ritual_set_36QWebEngineDesktopMediaRequestPrivate17didSelectOrCanc'
        'el',
        value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QWebEngineDesktopMediaRequestPrivate::
    QWebEngineDesktopMediaRequestPrivate(QtWebEngineCore::
    DesktopMediaController *controller)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: member
    access into incomplete type 'QtWebEngineCore::DesktopMediaController'.
    """
    raise NotImplementedError(
        "'QWebEngineDesktopMediaRequestPrivate.__init__' has no cute "
        "function yet. Qt's "
        "'QWebEngineDesktopMediaRequestPrivate::QWebEngineDesktopMediaReques"
        "tPrivate(QtWebEngineCore::DesktopMediaController *controller)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: member access into incomplete "
        "type 'QtWebEngineCore::DesktopMediaController'.")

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
  def cancel(*__, **_) -> Never:
    """
    Qt's 'void QWebEngineDesktopMediaRequestPrivate::cancel()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: member access into incomplete type
    'QtWebEngineCore::DesktopMediaController'.
    """
    raise NotImplementedError(
        "'QWebEngineDesktopMediaRequestPrivate.cancel' has no cute function "
        "yet. Qt's 'void QWebEngineDesktopMediaRequestPrivate::cancel()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: member access into incomplete "
        "type 'QtWebEngineCore::DesktopMediaController'.")

  @staticmethod
  def selectScreen(*__, **_) -> Never:
    """
    Qt's 'void QWebEngineDesktopMediaRequestPrivate::selectScreen(const
    QModelIndex &index)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: comparison of distinct
    pointer types ('const QAbstractItemModel *' and 'pointer' (aka
    'QWebEngineMediaSourceModel *')).
    """
    raise NotImplementedError(
        "'QWebEngineDesktopMediaRequestPrivate.selectScreen' has no cute "
        "function yet. Qt's 'void "
        "QWebEngineDesktopMediaRequestPrivate::selectScreen(const "
        "QModelIndex &index)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: "
        "comparison of distinct pointer types ('const QAbstractItemModel *' "
        "and 'pointer' (aka 'QWebEngineMediaSourceModel *')).")

  @staticmethod
  def selectWindow(*__, **_) -> Never:
    """
    Qt's 'void QWebEngineDesktopMediaRequestPrivate::selectWindow(const
    QModelIndex &index)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: comparison of distinct
    pointer types ('const QAbstractItemModel *' and 'pointer' (aka
    'QWebEngineMediaSourceModel *')).
    """
    raise NotImplementedError(
        "'QWebEngineDesktopMediaRequestPrivate.selectWindow' has no cute "
        "function yet. Qt's 'void "
        "QWebEngineDesktopMediaRequestPrivate::selectWindow(const "
        "QModelIndex &index)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: "
        "comparison of distinct pointer types ('const QAbstractItemModel *' "
        "and 'pointer' (aka 'QWebEngineMediaSourceModel *')).")
