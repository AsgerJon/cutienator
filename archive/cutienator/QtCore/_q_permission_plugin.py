"""
QPermissionPlugin binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qpermissions_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QPermissionPlugin to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import WAIT
from ..occult import Rituals
from . import Qt, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QPermission
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPermission = WAIT['QPermission']


class QPermissionPlugin(QObject):
  """
  The cute side of Qt's QPermissionPlugin: a plain Python object standing in
  front of one C++ QPermissionPlugin.

  It is built on the cute 'QObject', as Qt's QPermissionPlugin is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPermissionPlugin that has a ritual and that Python
  can call so far, 1 name in all: 'checkPermission'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPermissionPlugin::~QPermissionPlugin()': the destructor: Python
    never removes a C++ QPermissionPlugin.
  - Qt's 'void QPermissionPlugin::requestPermission(const QPermission
    &permission, const QPermissions::Private::PermissionCallback &callback)':
    names 'QPermissions::Private::PermissionCallback', which has no cute
    class yet.

  What to expect
  --------------

  - The C++ QPermissionPlugin is created at the first use, not by
    'QPermissionPlugin(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPermissionPlugin.
  - Qt tells when it has removed the C++ QPermissionPlugin. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QPermissionPlugin that has no cute function yet,
    'requestPermission', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPermissionPlugin'

  #  A C++ QPermissionPlugin Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPermissionPlugin'

  #  The functions Qt calls itself that QPermissionPlugin is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'requestPermission': (
          'void QPermissionPlugin::requestPermission(const QPermission &, '
          'const QPermissions::Private::PermissionCallback &)',
      ),
  }

  #  The functions Qt calls itself that QPermissionPlugin is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'checkPermission': (
          ('_ZN17QPermissionPlugin15checkPermissionERK11QPermission',
           ('int', 'enum', 'QtCore:Qt.PermissionStatus'),
           (
               ('address', 'value', 'QtCore:QPermission'),
           )),
      ),
  }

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPermissionPlugin::QPermissionPlugin()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpermissionplugin.html#QPermissionPlugin
    """
    #  QPermissionPlugin::QPermissionPlugin()
    self._noteCreation(QPermissionPlugin, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QPermissionPluginC1Ev',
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

  @overload(QPermission)
  @abstract
  def checkPermission(self, permission: QPermission) -> Qt.PermissionStatus:
    """
    Qt's 'Qt::PermissionStatus QPermissionPlugin::checkPermission(const
    QPermission &permission)', an abstract method: a class built on
    QPermissionPlugin writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qpermissionplugin.html#checkPermission

    Parameters
    ----------

    permission : QPermission
      Passed on as a value: Qt reads the C++ QPermission, which stays
      Python's own.

    Returns
    -------

    Qt.PermissionStatus
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.PermissionStatus(number)' gives.
    """

  @staticmethod
  def requestPermission(*__, **_) -> Never:
    """
    Qt's 'void QPermissionPlugin::requestPermission(const QPermission
    &permission, const QPermissions::Private::PermissionCallback &callback)':
    names 'QPermissions::Private::PermissionCallback', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QPermissionPlugin.requestPermission' has no cute function yet. "
        "Qt's 'void QPermissionPlugin::requestPermission(const QPermission "
        "&permission, const QPermissions::Private::PermissionCallback "
        "&callback)': names 'QPermissions::Private::PermissionCallback', "
        "which has no cute class yet.")
