"""
QCoapResourceDiscoveryReplyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCoap/6.12.0/QtCoap/private/qcoapresourcediscoveryreply_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QCoapResourceDiscoveryReplyPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QtCoap, QCoapReplyPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
  from ..QtNetwork import QHostAddress
  from . import QCoapMessage, QCoapRequest, QCoapResource
  from . import QCoapResourceDiscoveryReply
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QCoapMessage = WAIT['QCoapMessage']
  QCoapRequest = WAIT['QCoapRequest']
  QHostAddress = WAIT['QHostAddress']


class QCoapResourceDiscoveryReplyPrivate(QCoapReplyPrivate):
  """
  The cute side of Qt's QCoapResourceDiscoveryReplyPrivate: a plain Python
  object standing in front of one C++ QCoapResourceDiscoveryReplyPrivate.

  It is built on the cute 'QCoapReplyPrivate', as Qt's
  QCoapResourceDiscoveryReplyPrivate is built on Qt's QCoapReplyPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QCoapResourceDiscoveryReplyPrivate that has a ritual
  and that Python can call so far, 3 names in all: '_q_setContent',
  'resourcesFromCoreLinkList', 'q_func'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  QCoapResourceDiscoveryReplyPrivate that Python can read are attributes, 1
  in all: 'resources'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCoapResourceDiscoveryReply
    *QCoapResourceDiscoveryReplyPrivate::q_func() const': takes in Python
    what 'QCoapResourceDiscoveryReply
    *QCoapResourceDiscoveryReplyPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QCoapResourceDiscoveryReplyPrivate is created at the first use,
    not by 'QCoapResourceDiscoveryReplyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCoapResourceDiscoveryReplyPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QHostAddress, QByteArray)
  def resourcesFromCoreLinkList(
      sender: QHostAddress,
      data: QByteArray,
  ) -> QList[QCoapResource]:
    """
    Calls Qt's 'QList<QCoapResource>
    QCoapResourceDiscoveryReplyPrivate::resourcesFromCoreLinkList(const
    QHostAddress &sender, const QByteArray &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapresourcediscoveryreplyprivate.html

    Parameters
    ----------

    sender : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QList[QCoapResource]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QCoapResource>
    #      QCoapResourceDiscoveryReplyPrivate::resourcesFromCoreLinkList(
    #      const QHostAddress &sender, const QByteArray &data)
    address = Rituals.callFrom(
        'QtCoap',
        'ritual_ZN34QCoapResourceDiscoveryReplyPrivate25resourcesFromCoreLi'
        'nkListERK12QHostAddressRK10QByteArray',
        CuteMixin._valueOf(sender), CuteMixin._valueOf(data),
    )
    from . import QCoapResource
    return QList[QCoapResource]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCoapResourceDiscoveryReplyPrivate'

  #  What C++ makes a QCoapResourceDiscoveryReplyPrivate of, unasked, where a
  #  QCoapResourceDiscoveryReplyPrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QCoapResourceDiscoveryReplyPrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QCoapRequest',)

  #  A C++ QCoapResourceDiscoveryReplyPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCoapResourceDiscoveryReplyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCoapResourceDiscoveryReplyPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  resources = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @resources.GET
  def _getResources(self) -> QList[QCoapResource]:
    """
    Reads Qt's data member 'QList<QCoapResource>
    QCoapResourceDiscoveryReplyPrivate::resources' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCoapResourceDiscoveryReplyPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QCoapResource>
    #      QCoapResourceDiscoveryReplyPrivate::resources
    address = self.uglySide.call(
        'ritual_get_34QCoapResourceDiscoveryReplyPrivate9resources',
    )
    from . import QCoapResource
    return QList[QCoapResource]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @resources.SET
  def _setResources(self, value: QList[QCoapResource]) -> None:
    """
    Writes Qt's data member 'QList<QCoapResource>
    QCoapResourceDiscoveryReplyPrivate::resources'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QCoapResource
    if isinstance(value, (list, tuple)):
      value = QList[QCoapResource](value)
    if not isinstance(value, QList[QCoapResource]):
      raise TypeException('resources', value, QList[QCoapResource])
    #  writes the data member QList<QCoapResource>
    #      QCoapResourceDiscoveryReplyPrivate::resources
    self.uglySide.call(
        'ritual_set_34QCoapResourceDiscoveryReplyPrivate9resources',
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

  @overload(QCoapRequest)
  def __init__(self, request: QCoapRequest) -> None:
    """
    Notes what was given, for Qt's
    'QCoapResourceDiscoveryReplyPrivate::QCoapResourceDiscoveryReplyPrivate(
    const QCoapRequest &request)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapresourcediscoveryreplyprivate.html

    Parameters
    ----------

    request : QCoapRequest
      Passed on as a value: Qt reads the C++ QCoapRequest, which stays
      Python's own.
    """
    #  QCoapResourceDiscoveryReplyPrivate::
    #      QCoapResourceDiscoveryReplyPrivate(const QCoapRequest &request)
    self._noteCreation(
        QCoapResourceDiscoveryReplyPrivate, lambda: Rituals.callFrom(
            'QtCoap',
            'ritual_ZN34QCoapResourceDiscoveryReplyPrivateC1ERK12QCoapReque'
            'st',
            self._valueOf(request),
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

  @overload(QHostAddress, QCoapMessage, QtCoap.ResponseCode)
  def _q_setContent(
      self,
      sender: QHostAddress,
      msg: QCoapMessage,
      code: QtCoap.ResponseCode,
  ) -> None:
    """
    Calls Qt's 'void QCoapResourceDiscoveryReplyPrivate::_q_setContent(const
    QHostAddress &sender, const QCoapMessage &a1, QtCoap::ResponseCode a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapresourcediscoveryreplyprivate.html

    Parameters
    ----------

    sender : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    msg : QCoapMessage
      Passed on as a value: Qt reads the C++ QCoapMessage, which stays
      Python's own.

    code : QtCoap.ResponseCode
      Passed on as its number.
    """
    #  void QCoapResourceDiscoveryReplyPrivate::_q_setContent(const
    #      QHostAddress &sender, const QCoapMessage &a1, QtCoap::ResponseCode
    #      a2)
    ritual = (
        'ritual_ZN34QCoapResourceDiscoveryReplyPrivate13_q_setContentERK12Q'
        'HostAddressRK12QCoapMessageN6QtCoap12ResponseCodeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN34QCoapResourceDiscoveryReplyPrivate13_q_setContent'
          'ERK12QHostAddressRK12QCoapMessageN6QtCoap12ResponseCodeE')
    self.uglySide.call(
        ritual, self._valueOf(sender), self._valueOf(msg), code.value,
    )

  def q_func(self) -> Optional[QCoapResourceDiscoveryReply]:
    """
    Calls Qt's 'QCoapResourceDiscoveryReply
    *QCoapResourceDiscoveryReplyPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapresourcediscoveryreplyprivate.html#q_func

    Returns
    -------

    Optional[QCoapResourceDiscoveryReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCoapResourceDiscoveryReply
    #      *QCoapResourceDiscoveryReplyPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN34QCoapResourceDiscoveryReplyPrivate6q_funcEv',
    )
    from . import QCoapResourceDiscoveryReply
    return QCoapResourceDiscoveryReply._cuteAt(address)
