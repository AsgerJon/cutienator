"""
Qt3DQuick3DRenderPlugin binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written whole by hand on 2026-12-12 from the records of
#  Qt3DQuickRender/qt3dquick3drenderplugin.h, Qt 6.12.0, in the place of
#  the stand-in ClassGenerator wrote (gap list of 2026-12-12, group
#  standins), on the hand ritual file
#  Qt3DQuickRenderRituals/qt3_d_quick3_d_render_plugin.cpp, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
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


class Qt3DQuick3DRenderPlugin(QQmlExtensionPlugin):
  """
  The cute side of Qt's Qt3DQuick3DRenderPlugin: a plain Python object
  standing in front of one C++ Qt3DQuick3DRenderPlugin.

  It is built on the cute 'QQmlExtensionPlugin', as Qt's
  Qt3DQuick3DRenderPlugin is built on Qt's QQmlExtensionPlugin, and has
  everything that class has.

  Qt3DQuick3DRenderPlugin is the plugin class of the QML module
  'Qt3D.Render'. No Qt installs its header: Qt builds the class into that
  module's QML plugin alone ('qml/Qt3D/Render/libquick3drenderplugin.so'
  on Linux), which offers none of its functions by name, and Qt documents
  no C++ page for it. The ritual file carries the class as Qt declares
  it, what moc writes for it and its one function, from Qt's source, so
  the C++ object Python makes is one the target file of Qt3DQuickRender
  made. Its meta-object is a second one beside that of Qt's plugin:
  'qobject_cast' between an object made here and the one the QML engine
  makes from Qt's plugin does not match, and 'metaObject().className()'
  names 'Qt3DQuick3DRenderPlugin' for both.

  What exists
  -----------

  Every function of Qt's Qt3DQuick3DRenderPlugin that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'tr',
  'registerTypes'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DQuick3DRenderPlugin::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int Qt3DQuick3DRenderPlugin::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What to expect
  --------------

  - The C++ Qt3DQuick3DRenderPlugin is made at once by
    'Qt3DQuick3DRenderPlugin(...)': Qt watches it from then on.
  - 'registerTypes' runs Qt's own, which does nothing when it runs: Qt's
    body only takes the addresses of two functions of Qt3DQuickRender so
    that the linker keeps Qt's plugin joined to that library, which
    registers the QML module 'Qt3D.Render' and its node factory itself as
    it is loaded. A class of a program built on Qt3DQuick3DRenderPlugin may
    write 'registerTypes' anew, and Qt calls that.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DQuick3DRenderPlugin.
  - Qt tells when it has removed the C++ Qt3DQuick3DRenderPlugin. Every call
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
    Calls Qt's 'QString Qt3DQuick3DRenderPlugin::tr(const char *s, const
    char *c, int n)', which Q_OBJECT declares.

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
    #  QString Qt3DQuick3DRenderPlugin::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN23Qt3DQuick3DRenderPlugin2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DQuick3DRenderPlugin'

  #  What C++ makes a Qt3DQuick3DRenderPlugin of, unasked, where a
  #  Qt3DQuick3DRenderPlugin is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  Qt3DQuick3DRenderPlugin is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ Qt3DQuick3DRenderPlugin Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DQuick3DRenderPlugin'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DQuick3DRenderPlugin::metaObject()
    const', which Q_OBJECT declares.

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DQuick3DRenderPlugin::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23Qt3DQuick3DRenderPlugin10metaObjectEv',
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
    'Qt3DQuick3DRenderPlugin::Qt3DQuick3DRenderPlugin(QObject *parent)' at
    once: Qt watches the object from then on.

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DQuick3DRenderPlugin::Qt3DQuick3DRenderPlugin(QObject *parent)
    self._noteCreation(Qt3DQuick3DRenderPlugin, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN23Qt3DQuick3DRenderPluginC1EP7QObject',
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
    Calls Qt's 'void Qt3DQuick3DRenderPlugin::registerTypes(const char
    *uri)', which does nothing when it runs; see the class.

    Parameters
    ----------

    uri : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void Qt3DQuick3DRenderPlugin::registerTypes(const char *uri)
    ritual = 'ritual_ZN23Qt3DQuick3DRenderPlugin13registerTypesEPKc'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23Qt3DQuick3DRenderPlugin13registerTypesEPKc'
    self.uglySide.call(ritual, self._bytesOf(uri))
