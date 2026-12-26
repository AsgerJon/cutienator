"""
QWaylandQtShell binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositorQtShell/qwaylandqtshell.h, Qt 6.12.0. Changes made here
#  are lost, save the base class, what stands on it and 'findIn', by hand on
#  2026-12-26 (the ledger's P339), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtWaylandCompositor import QWaylandCompositorExtension

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QWaylandQtShellChrome, QWaylandQtShellSurface
  from ..QtCore import QByteArray, QMetaObject
  from ..QtWaylandCompositor import QWaylandCompositor, QWaylandObject
  from ..QtWaylandCompositor import QWaylandResource, QWaylandSurface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWaylandCompositor = WAIT['QWaylandCompositor']
  QWaylandQtShellChrome = WAIT['QWaylandQtShellChrome']
  QWaylandQtShellSurface = WAIT['QWaylandQtShellSurface']
  QWaylandResource = WAIT['QWaylandResource']
  QWaylandSurface = WAIT['QWaylandSurface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandQtShell(QWaylandCompositorExtension):
  """
  The cute side of Qt's QWaylandQtShell: a plain Python object standing in
  front of one C++ QWaylandQtShell.

  It is built on the cute 'QWaylandCompositorExtension', as Qt's
  QWaylandQtShell is built on Qt's QWaylandCompositorExtension, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandQtShell that has a ritual and that Python
  can call so far, 9 names in all: 'metaObject', 'tr', 'initialize',
  'interface', 'interfaceName', 'registerChrome', 'unregisterChrome',
  'qtShellSurfaceRequested', 'qtShellSurfaceCreated'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandQtShell::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QWaylandQtShell::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  7 of the 20 functions Qt declares: 7 not a gap.

  What to expect
  --------------

  - The C++ QWaylandQtShell is created by 'QWaylandQtShell(...)' at once,
    as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QWaylandQtShell.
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
    Calls Qt's 'QString QWaylandQtShell::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandqtshell.html#tr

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
    #  QString QWaylandQtShell::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN15QWaylandQtShell2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def interface() -> Optional[int]:
    """
    Calls Qt's 'const struct wl_interface *QWaylandQtShell::interface()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandqtshell.html#interface

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const struct wl_interface *', as a number;
      None when Qt gave back no address.
    """
    #  const struct wl_interface *QWaylandQtShell::interface()
    return Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN15QWaylandQtShell9interfaceEv',
    )

  @staticmethod
  def interfaceName() -> QByteArray:
    """
    Calls Qt's 'QByteArray QWaylandQtShell::interfaceName()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandqtshell.html#interfaceName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QWaylandQtShell::interfaceName()
    address = Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN15QWaylandQtShell13interfaceNameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def findIn(
      container: Optional[QWaylandObject],
  ) -> Optional[QWaylandQtShell]:
    """
    Gives the QWaylandQtShell among the extensions of 'container', or None
    where it has none. Written by hand on 2026-12-26, as the 'findIn' of the
    class template Qt's QWaylandQtShell is built on (the ledger's P339).

    Parameters
    ----------

    container : Optional[QWaylandObject]
      Most often the compositor.

    Raises
    ------

    TypeException
      'container' is something else.
    """
    return QWaylandQtShell._findIn(container)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandQtShell'
  #  The signals Qt declares in QWaylandQtShell, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('qtShellSurfaceRequested', 'qtShellSurfaceCreated')

  #  What C++ makes a QWaylandQtShell of, unasked, where a QWaylandQtShell is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QWaylandQtShell is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QWaylandCompositor',)

  #  A C++ QWaylandQtShell Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandQtShell'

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
    QWaylandQtShell is built on writes it (the ledger's P339).
    """
    return QWaylandQtShell.interface()

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWaylandQtShell::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandqtshell.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandQtShell::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QWaylandQtShell10metaObjectEv')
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
    Calls Qt's 'QWaylandQtShell::QWaylandQtShell()' at once: Qt watches the
    object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshell.html#QWaylandQtShell
    """
    #  QWaylandQtShell::QWaylandQtShell()
    self._noteCreation(QWaylandQtShell, lambda: Rituals.callFrom(
        'QtWaylandCompositorQtShell', 'ritual_ZN15QWaylandQtShellC1Ev',
    ))

  @overload(QWaylandCompositor)
  @overload(NoneType)
  def __init__(self, compositor: Optional[QWaylandCompositor]) -> None:
    """
    Calls Qt's 'QWaylandQtShell::QWaylandQtShell(QWaylandCompositor
    *compositor)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshell.html#QWaylandQtShell

    Parameters
    ----------

    compositor : Optional[QWaylandCompositor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QWaylandQtShell::QWaylandQtShell(QWaylandCompositor *compositor)
    self._noteCreation(QWaylandQtShell, lambda: Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN15QWaylandQtShellC1EP18QWaylandCompositor',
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
    Calls Qt's 'void QWaylandQtShell::initialize()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandqtshell.html#initialize
    """
    #  void QWaylandQtShell::initialize()
    ritual = 'ritual_ZN15QWaylandQtShell10initializeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QWaylandQtShell10initializeEv'
    self.uglySide.call(ritual)

  @overload(QWaylandQtShellChrome)
  def registerChrome(self, chrome: QWaylandQtShellChrome) -> None:
    """
    Calls Qt's 'void QWaylandQtShell::registerChrome(QWaylandQtShellChrome
    *chrome)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshell.html#registerChrome

    Parameters
    ----------

    chrome : QWaylandQtShellChrome
      Passed on as the address of its C++ object.
    """
    #  void QWaylandQtShell::registerChrome(QWaylandQtShellChrome *chrome)
    self.uglySide.call(
        'ritual_ZN15QWaylandQtShell14registerChromeEP21QWaylandQtShellChrom'
        'e',
        self._addressOf(chrome),
    )

  @overload(QWaylandQtShellChrome)
  @overload(NoneType)
  def unregisterChrome(
      self,
      chrome: Optional[QWaylandQtShellChrome],
  ) -> None:
    """
    Calls Qt's 'void QWaylandQtShell::unregisterChrome(QWaylandQtShellChrome
    *chrome)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshell.html#unregisterChrome

    Parameters
    ----------

    chrome : Optional[QWaylandQtShellChrome]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQtShell::unregisterChrome(QWaylandQtShellChrome *chrome)
    self.uglySide.call(
        'ritual_ZN15QWaylandQtShell16unregisterChromeEP21QWaylandQtShellChr'
        'ome',
        self._addressOf(chrome),
    )

  @overload(QWaylandSurface, QWaylandResource)
  @overload(NoneType, QWaylandResource)
  def qtShellSurfaceRequested(
      self,
      surface: Optional[QWaylandSurface],
      resource: QWaylandResource,
  ) -> None:
    """
    Calls Qt's 'void QWaylandQtShell::qtShellSurfaceRequested(QWaylandSurface
    *surface, const QWaylandResource &resource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshell.html#qtShellSurfaceRequested

    Parameters
    ----------

    surface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resource : QWaylandResource
      Passed on as a value: Qt reads the C++ QWaylandResource, which stays
      Python's own.
    """
    #  void QWaylandQtShell::qtShellSurfaceRequested(QWaylandSurface
    #      *surface, const QWaylandResource &resource)
    self.uglySide.call(
        'ritual_ZN15QWaylandQtShell23qtShellSurfaceRequestedEP15QWaylandSur'
        'faceRK16QWaylandResource',
        self._addressOf(surface), self._valueOf(resource),
    )

  @overload(QWaylandQtShellSurface)
  @overload(NoneType)
  def qtShellSurfaceCreated(
      self,
      qtShellSurface: Optional[QWaylandQtShellSurface],
  ) -> None:
    """
    Calls Qt's 'void
    QWaylandQtShell::qtShellSurfaceCreated(QWaylandQtShellSurface
    *qtShellSurface)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshell.html#qtShellSurfaceCreated

    Parameters
    ----------

    qtShellSurface : Optional[QWaylandQtShellSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQtShell::qtShellSurfaceCreated(QWaylandQtShellSurface
    #      *qtShellSurface)
    self.uglySide.call(
        'ritual_ZN15QWaylandQtShell21qtShellSurfaceCreatedEP22QWaylandQtShe'
        'llSurface',
        self._addressOf(qtShellSurface),
    )
