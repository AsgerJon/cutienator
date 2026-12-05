"""
QNetworkCookieJarPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkcookiejar_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QNetworkCookieJarPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QNetworkCookieJar


class QNetworkCookieJarPrivate(QObjectPrivate):
  """
  The cute side of Qt's QNetworkCookieJarPrivate: a plain Python object
  standing in front of one C++ QNetworkCookieJarPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QNetworkCookieJarPrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QNetworkCookieJarPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QNetworkCookieJarPrivate that Python can read are attributes, 1 in all:
  'allCookies'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QNetworkCookieJar *QNetworkCookieJarPrivate::q_func() const':
    takes in Python what 'QNetworkCookieJar
    *QNetworkCookieJarPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QNetworkCookieJarPrivate is created at the first use, not by
    'QNetworkCookieJarPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNetworkCookieJarPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkCookieJarPrivate'

  #  A C++ QNetworkCookieJarPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNetworkCookieJarPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNetworkCookieJarPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  allCookies = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @allCookies.GET
  def _getAllCookies(self) -> QList[QNetworkCookie]:
    """
    Reads Qt's data member 'QList<QNetworkCookie>
    QNetworkCookieJarPrivate::allCookies' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QNetworkCookieJarPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QNetworkCookie>
    #      QNetworkCookieJarPrivate::allCookies
    address = self.uglySide.call(
        'ritual_get_24QNetworkCookieJarPrivate10allCookies',
    )
    from . import QNetworkCookie
    return QList[QNetworkCookie]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @allCookies.SET
  def _setAllCookies(self, value: QList[QNetworkCookie]) -> None:
    """
    Writes Qt's data member 'QList<QNetworkCookie>
    QNetworkCookieJarPrivate::allCookies'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QNetworkCookie
    if isinstance(value, (list, tuple)):
      value = QList[QNetworkCookie](value)
    if not isinstance(value, QList[QNetworkCookie]):
      raise TypeException('allCookies', value, QList[QNetworkCookie])
    #  writes the data member QList<QNetworkCookie>
    #      QNetworkCookieJarPrivate::allCookies
    self.uglySide.call(
        'ritual_set_24QNetworkCookieJarPrivate10allCookies',
        self._valueOf(value),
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
    'QNetworkCookieJarPrivate::QNetworkCookieJarPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcookiejarprivate.html
    """
    #  QNetworkCookieJarPrivate::QNetworkCookieJarPrivate()
    self._noteCreation(QNetworkCookieJarPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN24QNetworkCookieJarPrivateC1Ev',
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

  def q_func(self) -> Optional[QNetworkCookieJar]:
    """
    Calls Qt's 'QNetworkCookieJar *QNetworkCookieJarPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcookiejarprivate.html#q_func

    Returns
    -------

    Optional[QNetworkCookieJar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkCookieJar *QNetworkCookieJarPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QNetworkCookieJarPrivate6q_funcEv',
    )
    from . import QNetworkCookieJar
    return QNetworkCookieJar._cuteAt(address)
