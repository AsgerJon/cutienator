"""
QNetworkReplyFileImplPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkreplyfileimpl_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QNetworkReplyFileImplPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QNetworkReplyPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QNetworkReplyFileImpl

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNetworkReplyFileImplPrivate(QNetworkReplyPrivate):
  """
  The cute side of Qt's QNetworkReplyFileImplPrivate: a plain Python object
  standing in front of one C++ QNetworkReplyFileImplPrivate.

  It is built on the cute 'QNetworkReplyPrivate', as Qt's
  QNetworkReplyFileImplPrivate is built on Qt's QNetworkReplyPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QNetworkReplyFileImplPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QNetworkReplyFileImplPrivate that Python can read are attributes, 2 in all:
  'managerPrivate', 'realFile'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QNetworkReplyFileImpl *QNetworkReplyFileImplPrivate::q_func()
    const': takes in Python what 'QNetworkReplyFileImpl
    *QNetworkReplyFileImplPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QFile>
    QNetworkReplyFileImplPrivate::realFile': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QNetworkReplyFileImplPrivate is created at the first use, not by
    'QNetworkReplyFileImplPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNetworkReplyFileImplPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkReplyFileImplPrivate'

  #  A C++ QNetworkReplyFileImplPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNetworkReplyFileImplPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNetworkReplyFileImplPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  managerPrivate = Field()
  realFile = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @managerPrivate.GET
  def _getManagerPrivate(self) -> Optional[QNetworkAccessManagerPrivate]:
    """
    Reads Qt's data member 'QNetworkAccessManagerPrivate *
    QNetworkReplyFileImplPrivate::managerPrivate'.
    """
    #  reads the data member QNetworkAccessManagerPrivate *
    #      QNetworkReplyFileImplPrivate::managerPrivate
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyFileImplPrivate14managerPrivate',
    )
    from . import QNetworkAccessManagerPrivate
    return QNetworkAccessManagerPrivate._cuteAt(address)

  @realFile.GET
  def _getRealFile(self) -> Optional[QFile]:
    """
    Reads Qt's data member 'QPointer<QFile>
    QNetworkReplyFileImplPrivate::realFile'.
    """
    #  reads the data member QPointer<QFile>
    #      QNetworkReplyFileImplPrivate::realFile
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyFileImplPrivate8realFile',
    )
    from ..QtCore import QFile
    return QFile._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @managerPrivate.SET
  def _setManagerPrivate(self, value: QNetworkAccessManagerPrivate) -> None:
    """
    Writes Qt's data member 'QNetworkAccessManagerPrivate *
    QNetworkReplyFileImplPrivate::managerPrivate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QNetworkAccessManagerPrivate
    if not isinstance(value, (QNetworkAccessManagerPrivate, NoneType)):
      raise TypeException(
          'managerPrivate', value, QNetworkAccessManagerPrivate, NoneType)
    #  writes the data member QNetworkAccessManagerPrivate *
    #      QNetworkReplyFileImplPrivate::managerPrivate
    self.uglySide.call(
        'ritual_set_28QNetworkReplyFileImplPrivate14managerPrivate',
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkReplyFileImplPrivate::QNetworkReplyFileImplPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyfileimplprivate.html
    """
    #  QNetworkReplyFileImplPrivate::QNetworkReplyFileImplPrivate()
    self._noteCreation(
        QNetworkReplyFileImplPrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN28QNetworkReplyFileImplPrivateC1Ev',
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

  def q_func(self) -> Optional[QNetworkReplyFileImpl]:
    """
    Calls Qt's 'QNetworkReplyFileImpl
    *QNetworkReplyFileImplPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyfileimplprivate.html#q_func

    Returns
    -------

    Optional[QNetworkReplyFileImpl]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReplyFileImpl *QNetworkReplyFileImplPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN28QNetworkReplyFileImplPrivate6q_funcEv',
    )
    from . import QNetworkReplyFileImpl
    return QNetworkReplyFileImpl._cuteAt(address)
