"""
QDBusInterfacePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/6.12.0/QtDBus/private/qdbusinterface_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusInterfacePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QMetaObject
from . import QDBusAbstractInterfacePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QDBusInterface

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusInterfacePrivate(QDBusAbstractInterfacePrivate):
  """
  The cute side of Qt's QDBusInterfacePrivate: a plain Python object standing
  in front of one C++ QDBusInterfacePrivate.

  It is built on the cute 'QDBusAbstractInterfacePrivate', as Qt's
  QDBusInterfacePrivate is built on Qt's QDBusAbstractInterfacePrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QDBusInterfacePrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'metacall'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QDBusInterfacePrivate that Python can
  read are attributes, 1 in all: 'metaObject'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QDBusInterface *QDBusInterfacePrivate::q_func() const': takes
    in Python what 'QDBusInterface *QDBusInterfacePrivate::q_func()' takes.
  - Qt's 'QDBusInterfacePrivate::~QDBusInterfacePrivate()': the destructor:
    Python never removes a C++ QDBusInterfacePrivate.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on 'QDBusConnectionPrivate.

  What to expect
  --------------

  - The C++ QDBusInterfacePrivate is created at the first use, not by
    'QDBusInterfacePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDBusInterfacePrivate.
  - Each name of Qt's QDBusInterfacePrivate that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusInterfacePrivate'

  #  A C++ QDBusInterfacePrivate Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDBusInterfacePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusInterfacePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  metaObject = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metaObject.GET
  def _getMetaObject(self) -> Optional[QDBusMetaObject]:
    """
    Reads Qt's data member 'QDBusMetaObject *
    QDBusInterfacePrivate::metaObject'.
    """
    #  reads the data member QDBusMetaObject *
    #      QDBusInterfacePrivate::metaObject
    address = self.uglySide.call(
        'ritual_get_21QDBusInterfacePrivate10metaObject',
    )
    from . import QDBusMetaObject
    return QDBusMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metaObject.SET
  def _setMetaObject(self, value: QDBusMetaObject) -> None:
    """
    Writes Qt's data member 'QDBusMetaObject *
    QDBusInterfacePrivate::metaObject'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDBusMetaObject
    if not isinstance(value, (QDBusMetaObject, NoneType)):
      raise TypeException('metaObject', value, QDBusMetaObject, NoneType)
    #  writes the data member QDBusMetaObject *
    #      QDBusInterfacePrivate::metaObject
    self.uglySide.call(
        'ritual_set_21QDBusInterfacePrivate10metaObject',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QDBusInterfacePrivate::QDBusInterfacePrivate(const QString &serv,
    const QString &p, const QString &iface, const QDBusConnection &con)':
    leans on 'QDBusConnectionPrivate::sendWithReply(QDBusMessage const&,
    QDBus::CallMode, int)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusInterfacePrivate.__init__' has no cute function yet. Qt's "
        "'QDBusInterfacePrivate::QDBusInterfacePrivate(const QString &serv, "
        "const QString &p, const QString &iface, const QDBusConnection "
        "&con)': leans on "
        "'QDBusConnectionPrivate::sendWithReply(QDBusMessage const&, "
        "QDBus::CallMode, int)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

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

  def q_func(self) -> Optional[QDBusInterface]:
    """
    Calls Qt's 'QDBusInterface *QDBusInterfacePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusinterfaceprivate.html#q_func

    Returns
    -------

    Optional[QDBusInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDBusInterface *QDBusInterfacePrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QDBusInterfacePrivate6q_funcEv')
    from . import QDBusInterface
    return QDBusInterface._cuteAt(address)

  @overload(QMetaObject.Call, int, object)
  def metacall(self, c: QMetaObject.Call, id: int, argv: object) -> int:
    """
    Calls Qt's 'int QDBusInterfacePrivate::metacall(QMetaObject::Call c, int
    id, void **argv)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusinterfaceprivate.html#metacall

    Parameters
    ----------

    c : QMetaObject.Call
      Passed on as its number.

    id : int
      Passed on as it is.

    argv : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QDBusInterfacePrivate::metacall(QMetaObject::Call c, int id, void
    #      **argv)
    argv = self._memoryOf(argv, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZN21QDBusInterfacePrivate8metacallEN11QMetaObject4CallEiPPv',
        c.value, id, argv[0],
    )
