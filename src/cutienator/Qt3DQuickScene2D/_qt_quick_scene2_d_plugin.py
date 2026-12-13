"""
QtQuickScene2DPlugin binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written whole by hand on 2026-12-12 from the records of
#  Qt3DQuickScene2D/qtquickscene2dplugin.h, Qt 6.12.0, in the place of the
#  stand-in ClassGenerator wrote (gap list of 2026-12-12, group standins),
#  on the hand ritual file
#  Qt3DQuickScene2DRituals/qt_quick_scene2_d_plugin.cpp, and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject
from ..QtQml import QQmlExtensionPlugin

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QtQuickScene2DPlugin(QQmlExtensionPlugin):
  """
  The cute side of Qt's QtQuickScene2DPlugin: a plain Python object
  standing in front of one C++ QtQuickScene2DPlugin.

  It is built on the cute 'QQmlExtensionPlugin', as Qt's
  QtQuickScene2DPlugin is built on Qt's QQmlExtensionPlugin, and has
  everything that class has.

  QtQuickScene2DPlugin is the plugin class of the QML module
  'QtQuick.Scene2D'. No Qt installs its header: Qt builds the class into
  that module's QML plugin alone
  ('qml/QtQuick/Scene2D/libqtquickscene2dplugin.so' on Linux), which
  offers none of its functions by name, and Qt documents no C++ page for
  it. The ritual file carries the class as Qt declares it, what moc writes
  for it and its one function, from Qt's source, so the C++ object Python
  makes is one the target file of Qt3DQuickScene2D made. Its meta-object
  is a second one beside that of Qt's plugin: 'qobject_cast' between an
  object made here and the one the QML engine makes from Qt's plugin does
  not match, and 'metaObject().className()' names 'QtQuickScene2DPlugin'
  for both.

  What exists
  -----------

  Every function of Qt's QtQuickScene2DPlugin that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'tr',
  'registerTypes'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtQuickScene2DPlugin::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QtQuickScene2DPlugin::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What to expect
  --------------

  - The C++ QtQuickScene2DPlugin is made at once by
    'QtQuickScene2DPlugin(...)': Qt watches it from then on.
  - 'registerTypes' runs Qt's own, which does nothing when it runs: Qt's
    body only takes the addresses of two functions of Qt3DQuickScene2D so
    that the linker keeps Qt's plugin joined to that library, which
    registers the QML module 'QtQuick.Scene2D' itself as it is loaded, and
    tells the render aspect of Qt3DRender of its plugin 'scene2d' as the
    application is made. A class of a program built on QtQuickScene2DPlugin
    may write 'registerTypes' anew, and Qt calls that.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtQuickScene2DPlugin.
  - Qt tells when it has removed the C++ QtQuickScene2DPlugin. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QtQuickScene2DPlugin::tr(const char *s, const char
    *c, int n)', which Q_OBJECT declares.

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
    #  QString QtQuickScene2DPlugin::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'Qt3DQuickScene2D', 'ritual_ZN20QtQuickScene2DPlugin2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtQuickScene2DPlugin'

  #  What C++ makes a QtQuickScene2DPlugin of, unasked, where a
  #  QtQuickScene2DPlugin is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QtQuickScene2DPlugin is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QtQuickScene2DPlugin Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtQuickScene2DPlugin'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QtQuickScene2DPlugin::metaObject()
    const', which Q_OBJECT declares.

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtQuickScene2DPlugin::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QtQuickScene2DPlugin10metaObjectEv',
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
    Calls Qt's
    'QtQuickScene2DPlugin::QtQuickScene2DPlugin(QObject *parent)' at
    once: Qt watches the object from then on.

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QtQuickScene2DPlugin::QtQuickScene2DPlugin(QObject *parent)
    self._noteCreation(QtQuickScene2DPlugin, lambda: Rituals.callFrom(
        'Qt3DQuickScene2D', 'ritual_ZN20QtQuickScene2DPluginC1EP7QObject',
        self._addressOf(parent),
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

  @overload(str)
  @overload(NoneType)
  def registerTypes(self, uri: Optional[str]) -> None:
    """
    Calls Qt's 'void QtQuickScene2DPlugin::registerTypes(const char
    *uri)', which does nothing when it runs; see the class.

    Parameters
    ----------

    uri : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QtQuickScene2DPlugin::registerTypes(const char *uri)
    ritual = 'ritual_ZN20QtQuickScene2DPlugin13registerTypesEPKc'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QtQuickScene2DPlugin13registerTypesEPKc'
    self.uglySide.call(ritual, self._bytesOf(uri))
