"""
QWaylandTextInputManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandtextinputmanager.h, Qt 6.12.0. Changes made
#  here are lost, save the base class, what stands on it and 'findIn', by
#  hand on 2026-12-26 (the ledger's P339), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QWaylandCompositorExtension

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaObject
  from . import QWaylandCompositor, QWaylandObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWaylandCompositor = WAIT['QWaylandCompositor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandTextInputManager(QWaylandCompositorExtension):
  """
  The cute side of Qt's QWaylandTextInputManager: a plain Python object
  standing in front of one C++ QWaylandTextInputManager.

  It is built on the cute 'QWaylandCompositorExtension', as Qt's
  QWaylandTextInputManager is built on Qt's QWaylandCompositorExtension, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandTextInputManager that has a ritual and that
  Python can call so far, 5 names in all: 'metaObject', 'tr', 'initialize',
  'interface', 'interfaceName'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandTextInputManager::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QWaylandTextInputManager::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 13 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QWaylandTextInputManager is created by
    'QWaylandTextInputManager(...)' at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandTextInputManager.
  - Qt tells when it has removed the C++ QWaylandTextInputManager. Every call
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
    Calls Qt's 'QString QWaylandTextInputManager::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinputmanager.html#tr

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
    #  QString QWaylandTextInputManager::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN24QWaylandTextInputManager2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def interface() -> Optional[int]:
    """
    Calls Qt's 'const struct wl_interface
    *QWaylandTextInputManager::interface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputmanager.html#interface

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const struct wl_interface *', as a number;
      None when Qt gave back no address.
    """
    #  const struct wl_interface *QWaylandTextInputManager::interface()
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN24QWaylandTextInputManager9interfaceEv',
    )

  @staticmethod
  def interfaceName() -> QByteArray:
    """
    Calls Qt's 'QByteArray QWaylandTextInputManager::interfaceName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputmanager.html#interfaceName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QWaylandTextInputManager::interfaceName()
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN24QWaylandTextInputManager13interfaceNameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def findIn(
      container: Optional[QWaylandObject],
  ) -> Optional[QWaylandTextInputManager]:
    """
    Gives the QWaylandTextInputManager among the extensions of 'container',
    or None where it has none. Written by hand on 2026-12-26, as the 'findIn'
    of the class template Qt's QWaylandTextInputManager is built on (the
    ledger's P339).

    Parameters
    ----------

    container : Optional[QWaylandObject]
      Most often the compositor.

    Raises
    ------

    TypeException
      'container' is something else.
    """
    return QWaylandTextInputManager._findIn(container)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandTextInputManager'

  #  What C++ makes a QWaylandTextInputManager of, unasked, where a
  #  QWaylandTextInputManager is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QWaylandTextInputManager is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QWaylandCompositor',)

  #  A C++ QWaylandTextInputManager Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandTextInputManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def extensionInterface(self) -> Optional[int]:
    """
    Gives the address of the 'wl_interface' the extension is known by, as
    'interface' does. Written by hand on 2026-12-26: the class template Qt's
    QWaylandTextInputManager is built on writes it (the ledger's P339).
    """
    return QWaylandTextInputManager.interface()

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWaylandTextInputManager::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputmanager.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandTextInputManager::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QWaylandTextInputManager10metaObjectEv',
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
  def __init__(self) -> None:
    """
    Calls Qt's 'QWaylandTextInputManager::QWaylandTextInputManager()' at
    once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputmanager.html
    """
    #  QWaylandTextInputManager::QWaylandTextInputManager()
    self._noteCreation(QWaylandTextInputManager, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN24QWaylandTextInputManagerC1Ev',
    ))

  @overload(QWaylandCompositor)
  @overload(NoneType)
  def __init__(self, compositor: Optional[QWaylandCompositor]) -> None:
    """
    Calls Qt's
    'QWaylandTextInputManager::QWaylandTextInputManager(QWaylandCompositor
    *compositor)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputmanager.html

    Parameters
    ----------

    compositor : Optional[QWaylandCompositor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QWaylandTextInputManager::QWaylandTextInputManager(QWaylandCompositor
    #      *compositor)
    self._noteCreation(QWaylandTextInputManager, lambda: Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN24QWaylandTextInputManagerC1EP18QWaylandCompositor',
        self._addressOf(compositor),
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

  def initialize(self) -> None:
    """
    Calls Qt's 'void QWaylandTextInputManager::initialize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputmanager.html#initialize
    """
    #  void QWaylandTextInputManager::initialize()
    ritual = 'ritual_ZN24QWaylandTextInputManager10initializeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QWaylandTextInputManager10initializeEv'
    self.uglySide.call(ritual)
