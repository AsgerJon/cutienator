"""
QDBusAbstractAdaptorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/6.12.0/QtDBus/private/qdbusabstractadaptor_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QDBusAbstractAdaptorPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QDBusAbstractAdaptor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDBusAbstractAdaptor = WAIT['QDBusAbstractAdaptor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusAbstractAdaptorPrivate(QObjectPrivate):
  """
  The cute side of Qt's QDBusAbstractAdaptorPrivate: a plain Python object
  standing in front of one C++ QDBusAbstractAdaptorPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QDBusAbstractAdaptorPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QDBusAbstractAdaptorPrivate that has a ritual and
  that Python can call so far, 3 names in all: 'q_func',
  'retrieveIntrospectionXml', 'saveIntrospectionXml'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QDBusAbstractAdaptorPrivate that Python can read are attributes, 2 in all:
  'xml', 'autoRelaySignals'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QDBusAbstractAdaptor *QDBusAbstractAdaptorPrivate::q_func()
    const': takes in Python what 'QDBusAbstractAdaptor
    *QDBusAbstractAdaptorPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QDBusAbstractAdaptorPrivate is created at the first use, not by
    'QDBusAbstractAdaptorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDBusAbstractAdaptorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QDBusAbstractAdaptor)
  @overload(NoneType)
  def retrieveIntrospectionXml(
      adaptor: Optional[QDBusAbstractAdaptor],
  ) -> str:
    """
    Calls Qt's 'QString
    QDBusAbstractAdaptorPrivate::retrieveIntrospectionXml(
    QDBusAbstractAdaptor *adaptor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusabstractadaptorprivate.html

    Parameters
    ----------

    adaptor : Optional[QDBusAbstractAdaptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusAbstractAdaptorPrivate::retrieveIntrospectionXml(
    #      QDBusAbstractAdaptor *adaptor)
    return Rituals.callFrom(
        'QtDBus',
        'ritual_ZN27QDBusAbstractAdaptorPrivate24retrieveIntrospectionXmlEP'
        '20QDBusAbstractAdaptor',
        CuteMixin._addressOf(adaptor),
    )

  @staticmethod
  @overload(QDBusAbstractAdaptor, str)
  @overload(NoneType, str)
  def saveIntrospectionXml(
      adaptor: Optional[QDBusAbstractAdaptor],
      xml: str,
  ) -> None:
    """
    Calls Qt's 'void
    QDBusAbstractAdaptorPrivate::saveIntrospectionXml(QDBusAbstractAdaptor
    *adaptor, const QString &xml)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusabstractadaptorprivate.html

    Parameters
    ----------

    adaptor : Optional[QDBusAbstractAdaptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    xml : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDBusAbstractAdaptorPrivate::saveIntrospectionXml(
    #      QDBusAbstractAdaptor *adaptor, const QString &xml)
    Rituals.callFrom(
        'QtDBus',
        'ritual_ZN27QDBusAbstractAdaptorPrivate20saveIntrospectionXmlEP20QD'
        'BusAbstractAdaptorRK7QString',
        CuteMixin._addressOf(adaptor), xml,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusAbstractAdaptorPrivate'

  #  A C++ QDBusAbstractAdaptorPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDBusAbstractAdaptorPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusAbstractAdaptorPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  xml = Field()
  autoRelaySignals = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @xml.GET
  def _getXml(self) -> str:
    """
    Reads Qt's data member 'QString QDBusAbstractAdaptorPrivate::xml'.
    """
    #  reads the data member QString QDBusAbstractAdaptorPrivate::xml
    return self.uglySide.call('ritual_get_27QDBusAbstractAdaptorPrivate3xml')

  @autoRelaySignals.GET
  def _getAutoRelaySignals(self) -> bool:
    """
    Reads Qt's data member 'bool
    QDBusAbstractAdaptorPrivate::autoRelaySignals'.
    """
    #  reads the data member bool
    #      QDBusAbstractAdaptorPrivate::autoRelaySignals
    return self.uglySide.call(
        'ritual_get_27QDBusAbstractAdaptorPrivate16autoRelaySignals',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @xml.SET
  def _setXml(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusAbstractAdaptorPrivate::xml'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('xml', value, str)
    #  writes the data member QString QDBusAbstractAdaptorPrivate::xml
    self.uglySide.call('ritual_set_27QDBusAbstractAdaptorPrivate3xml', value)

  @autoRelaySignals.SET
  def _setAutoRelaySignals(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QDBusAbstractAdaptorPrivate::autoRelaySignals'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoRelaySignals', value, bool)
    #  writes the data member bool
    #      QDBusAbstractAdaptorPrivate::autoRelaySignals
    self.uglySide.call(
        'ritual_set_27QDBusAbstractAdaptorPrivate16autoRelaySignals', value,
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
    'QDBusAbstractAdaptorPrivate::QDBusAbstractAdaptorPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusabstractadaptorprivate.html
    """
    #  QDBusAbstractAdaptorPrivate::QDBusAbstractAdaptorPrivate()
    self._noteCreation(QDBusAbstractAdaptorPrivate, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN27QDBusAbstractAdaptorPrivateC1Ev',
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

  def q_func(self) -> Optional[QDBusAbstractAdaptor]:
    """
    Calls Qt's 'QDBusAbstractAdaptor *QDBusAbstractAdaptorPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusabstractadaptorprivate.html#q_func

    Returns
    -------

    Optional[QDBusAbstractAdaptor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDBusAbstractAdaptor *QDBusAbstractAdaptorPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QDBusAbstractAdaptorPrivate6q_funcEv',
    )
    from . import QDBusAbstractAdaptor
    return QDBusAbstractAdaptor._cuteAt(address)
