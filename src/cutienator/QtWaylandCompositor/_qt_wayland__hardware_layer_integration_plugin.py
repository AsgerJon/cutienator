"""
QtWayland::HardwareLayerIntegrationPlugin binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwlhardwarelayerintegrationplugin_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtWayland::HardwareLayerIntegrationPlugin to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject, QStringList
from . import QtWayland

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class HardwareLayerIntegrationPlugin(QObject):
  """
  The cute side of Qt's QtWayland::HardwareLayerIntegrationPlugin: a plain
  Python object standing in front of one C++
  QtWayland::HardwareLayerIntegrationPlugin.

  It is built on the cute 'QObject', as Qt's
  QtWayland::HardwareLayerIntegrationPlugin is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QtWayland::HardwareLayerIntegrationPlugin that has a
  ritual and that Python can call so far, 3 names in all: 'metaObject', 'tr',
  'create'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtWayland::HardwareLayerIntegrationPlugin::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QtWayland::HardwareLayerIntegrationPlugin::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QtWayland::HardwareLayerIntegrationPlugin::
    ~HardwareLayerIntegrationPlugin()': the destructor: Python never removes
    a C++ QtWayland::HardwareLayerIntegrationPlugin.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QtWayland::HardwareLayerIntegrationPlugin is created at the first
    use, not by 'QtWayland::HardwareLayerIntegrationPlugin(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtWayland::HardwareLayerIntegrationPlugin.
  - Qt tells when it has removed the C++
    QtWayland::HardwareLayerIntegrationPlugin. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QtWayland::HardwareLayerIntegrationPlugin::tr(const
    char *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-hardwarelayerintegrationplugin.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QtWayland::HardwareLayerIntegrationPlugin::tr(const char *s,
    #      const char *c, int n)
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN9QtWayland30HardwareLayerIntegrationPlugin2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtWayland::HardwareLayerIntegrationPlugin'

  #  A C++ QtWayland::HardwareLayerIntegrationPlugin Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtWayland_HardwareLayerIntegrationPlugin'

  #  The functions Qt calls itself that
  #  QtWayland::HardwareLayerIntegrationPlugin is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'create': (
          ('_ZN9QtWayland30HardwareLayerIntegrationPlugin6createERK7QString'
           'RK5QListIS1_E',
           ('address', 'address',
            'QtWaylandCompositor:QtWayland.HardwareLayerIntegration'),
           (
               ('address', 'text', ''),
               ('address', 'list', 'QList|text'),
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

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QtWayland::HardwareLayerIntegrationPlugin::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-hardwarelayerintegrationplugin.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *QtWayland::HardwareLayerIntegrationPlugin::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK9QtWayland30HardwareLayerIntegrationPlugin10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QtWayland::HardwareLayerIntegrationPlugin::
    HardwareLayerIntegrationPlugin(QObject *parent)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-hardwarelayerintegrationplugin.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QtWayland::HardwareLayerIntegrationPlugin::
    #      HardwareLayerIntegrationPlugin(QObject *parent)
    self._noteCreation(
        HardwareLayerIntegrationPlugin, lambda: Rituals.callFrom(
            'QtWaylandCompositor',
            'ritual_ZN9QtWayland30HardwareLayerIntegrationPluginC1EP7QObjec'
            't',
            self._addressOf(parent, 'QObject'),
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

  @overload(str, QStringList)
  @abstract
  def create(
      self,
      key: str,
      paramList: QStringList,
  ) -> Optional[QtWayland.HardwareLayerIntegration]:
    """
    Qt's 'HardwareLayerIntegration
    *QtWayland::HardwareLayerIntegrationPlugin::create(const QString &key,
    const QStringList &paramList)', an abstract method: a class built on
    HardwareLayerIntegrationPlugin writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-hardwarelayerintegrationplugin.html

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    paramList : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QtWayland.HardwareLayerIntegration]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
