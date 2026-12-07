"""
QNativeInterface::Private::QWaylandWindow binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformwindow_p.h, Qt 6.12.0. Changes made here
#  are lost, save '_surfaceRole', 'surfaceRole', written by hand on
#  2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMargins, QMetaObject, QRect
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMargins = WAIT['QMargins']
  QRect = WAIT['QRect']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandWindow(QObject):
  """
  The cute side of Qt's QNativeInterface::Private::QWaylandWindow: a plain
  Python object standing in front of one C++
  QNativeInterface::Private::QWaylandWindow.

  It is built on the cute 'QObject', as Qt's
  QNativeInterface::Private::QWaylandWindow is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QNativeInterface::Private::QWaylandWindow that has a
  ritual and that Python can call so far, 14 names in all: 'metaObject',
  'tr', 'surface', 'setCustomMargins', 'requestXdgActivationToken',
  'setSessionRestoreId', 'setExtendedWindowType', 'setParentControlGeometry',
  'surfaceCreated', 'surfaceDestroyed', 'surfaceRoleCreated',
  'surfaceRoleDestroyed', 'xdgActivationTokenCreated', '_surfaceRole'. None
  can be made from Python: one comes out of a function of another class that
  gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QNativeInterface::Private::QWaylandWindow::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QNativeInterface::Private::QWaylandWindow::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QNativeInterface::Private::QWaylandWindow::~QWaylandWindow()': the
    destructor: Python never removes a C++
    QNativeInterface::Private::QWaylandWindow.

  What has no ritual
  ------------------

  8 of the 25 functions Qt declares: 4 forbidden; 2 not a gap; 1 the class is
  abstract, so C++ cannot make one, and the Cute++ class does not fill in
  every function it leaves open; 1 a template.

  What to expect
  --------------

  - The C++ QNativeInterface::Private::QWaylandWindow is created at the first
    use, not by 'QNativeInterface::Private::QWaylandWindow(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNativeInterface::Private::QWaylandWindow.
  - Qt tells when it has removed the C++
    QNativeInterface::Private::QWaylandWindow. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
  - Each name of Qt's QNativeInterface::Private::QWaylandWindow that has no
    cute function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's templates choosing a type at the call, 'surfaceRole', are written by
    hand: the type is an argument, as 'surfaceRole<xdg_toplevel>()' is
    'surfaceRole(\'xdg_toplevel\')'.
  - Qt's '_surfaceRole', which gives a std::any, is written by hand: it
    gives what the std::any holds, the address of a Wayland object as an
    int, or None where it holds nothing.
  """

  #  The enums Qt writes inside QNativeInterface::Private::QWaylandWindow,
  #  each a class in here as in C++, and the names Qt has for the
  #  combinations of its flags enums.

  class WindowType(CuteNum):
    """
    The enum 'QNativeInterface::Private::QWaylandWindow::WindowType' of Qt,
    with the 5 names Qt gives in it.
    """

    Default = Kee[int](0)
    ToolTip = Kee[int](1)
    ComboBox = Kee[int](2)
    Menu = Kee[int](3)
    SubMenu = Kee[int](4)

  #  The classes Qt writes inside QNativeInterface::Private::QWaylandWindow,
  #  each a class in here as in C++.

  class TypeInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QNativeInterface::Private::QWaylandWindow::TypeInfo: a plain Python
    object standing in front of one C++
    QNativeInterface::Private::QWaylandWindow::TypeInfo.

    C++ hands a QNativeInterface::Private::QWaylandWindow::TypeInfo around as
    a copy, so every C++ QNativeInterface::Private::QWaylandWindow::TypeInfo
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QNativeInterface::Private::QWaylandWindow::TypeInfo
    yet. It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QNativeInterface::Private::QWaylandWindow::TypeInfo::~TypeInfo()': the
      destructor: Python removes its C++
      QNativeInterface::Private::QWaylandWindow::TypeInfo by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QNativeInterface::Private::QWaylandWindow::TypeInfo is created
      at the first use, not by
      'QNativeInterface::Private::QWaylandWindow::TypeInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QNativeInterface::Private::QWaylandWindow::TypeInfo
      back gives a copy the ritual made for Python, in a new cute
      QNativeInterface::Private::QWaylandWindow::TypeInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QNativeInterface::Private::QWaylandWindow::TypeInfo'

    #  Qt's '~QNativeInterface::Private::QWaylandWindow::TypeInfo()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QNativeInterface::Private::QWaylandWindow::TypeInfo behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QNativeInterface7Private14QWaylandWindow8TypeInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TypeInfo:
      """
      Gives a new QNativeInterface::Private::QWaylandWindow::TypeInfo made by
      Qt's copy constructor: a C++
      QNativeInterface::Private::QWaylandWindow::TypeInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QWaylandWindow.TypeInfo(self)

    def __deepcopy__(self, memo: dict) -> TypeInfo:
      """As '__copy__': C++ copies a QNativeInterface::Private::QWaylandWindow::TypeInfo whole."""
      return QWaylandWindow.TypeInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::Private::QWaylandWindow::TypeInfo::TypeInfo()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow-typeinfo.html
      """
      #  QNativeInterface::Private::QWaylandWindow::TypeInfo::TypeInfo()
      self._noteCreation(QWaylandWindow.TypeInfo, lambda: Rituals.callFrom(
          'QtGui',
          'ritual_ZN16QNativeInterface7Private14QWaylandWindow8TypeInfoC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QWaylandWindow.TypeInfo) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::Private::QWaylandWindow::TypeInfo::TypeInfo(const
      QNativeInterface::Private::QWaylandWindow::TypeInfo &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow-typeinfo.html

      Parameters
      ----------

      other : QWaylandWindow.TypeInfo
        Passed on as a value: Qt reads the C++
        QNativeInterface::Private::QWaylandWindow::TypeInfo, which stays
        Python's own.
      """
      #  QNativeInterface::Private::QWaylandWindow::TypeInfo::TypeInfo(const
      #      QNativeInterface::Private::QWaylandWindow::TypeInfo &other)
      self._noteCreation(QWaylandWindow.TypeInfo, lambda: Rituals.callFrom(
          'QtGui',
          'ritual_ZN16QNativeInterface7Private14QWaylandWindow8TypeInfoC1ER'
          'KS2_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Calls Qt's 'QString QNativeInterface::Private::QWaylandWindow::tr(const
    char *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html#tr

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
    #  QString QNativeInterface::Private::QWaylandWindow::tr(const char *s,
    #      const char *c, int n)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN16QNativeInterface7Private14QWaylandWindow2trEPKcS3_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNativeInterface::Private::QWaylandWindow'
  #  The signals Qt declares in QNativeInterface::Private::QWaylandWindow, by
  #  name; 'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'surfaceCreated', 'surfaceDestroyed', 'surfaceRoleCreated',
      'surfaceRoleDestroyed', 'xdgActivationTokenCreated',
  )

  #  A C++ QNativeInterface::Private::QWaylandWindow Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNativeInterface_Private_QWaylandWindow'

  #  The functions Qt calls itself that
  #  QNativeInterface::Private::QWaylandWindow is the first to declare and
  #  that cannot be handed to Python yet, each as Qt declares it. A class of
  #  a program that writes one of them anew is refused, since Qt would never
  #  call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'surface': (
          'wl_surface '
          '*QNativeInterface::Private::QWaylandWindow::surface() const',
      ),
      '_surfaceRole': (
          'std::any '
          'QNativeInterface::Private::QWaylandWindow::_surfaceRole() const',
      ),
  }

  #  The functions Qt calls itself that
  #  QNativeInterface::Private::QWaylandWindow is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'setCustomMargins': (
          ('_ZN16QNativeInterface7Private14QWaylandWindow16setCustomMargins'
           'ERK8QMargins',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QMargins'),
           )),
      ),
      'requestXdgActivationToken': (
          ('_ZN16QNativeInterface7Private14QWaylandWindow25requestXdgActiva'
           'tionTokenEj',
           ('nothing', 'nothing', ''),
           (
               ('unsigned int', 'number', ''),
           )),
      ),
      'setSessionRestoreId': (
          ('_ZN16QNativeInterface7Private14QWaylandWindow19setSessionRestor'
           'eIdERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'setExtendedWindowType': (
          ('_ZN16QNativeInterface7Private14QWaylandWindow21setExtendedWindo'
           'wTypeENS1_10WindowTypeE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtGui:QNativeInterface.Private.QWaylandWindow.WindowType'),
           )),
      ),
      'setParentControlGeometry': (
          ('_ZN16QNativeInterface7Private14QWaylandWindow24setParentControl'
           'GeometryERK5QRect',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRect'),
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
    *QNativeInterface::Private::QWaylandWindow::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *QNativeInterface::Private::QWaylandWindow::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QNativeInterface7Private14QWaylandWindow10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @abstract
  def surface(self) -> Optional[int]:
    """
    Qt's 'wl_surface *QNativeInterface::Private::QWaylandWindow::surface()
    const', an abstract method: a class built on QWaylandWindow writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'wl_surface *', as a number; None when Qt
      gave back no address.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QMargins)
  @abstract
  def setCustomMargins(self, margins: QMargins) -> None:
    """
    Qt's 'void
    QNativeInterface::Private::QWaylandWindow::setCustomMargins(const
    QMargins &margins)', an abstract method: a class built on QWaylandWindow
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html

    Parameters
    ----------

    margins : QMargins
      Passed on as a value: Qt reads the C++ QMargins, which stays Python's
      own.
    """

  @overload(str)
  @abstract
  def setSessionRestoreId(self, role: str) -> None:
    """
    Qt's 'void
    QNativeInterface::Private::QWaylandWindow::setSessionRestoreId(const
    QString &role)', an abstract method: a class built on QWaylandWindow
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html

    Parameters
    ----------

    role : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(WindowType)
  @abstract
  def setExtendedWindowType(self, windowType: WindowType) -> None:
    """
    Qt's 'void
    QNativeInterface::Private::QWaylandWindow::setExtendedWindowType(
    WindowType windowType)', an abstract method: a class built on
    QWaylandWindow writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html

    Parameters
    ----------

    windowType : WindowType
      Passed on as its number.
    """

  @overload(QRect)
  @abstract
  def setParentControlGeometry(self, parentAnchor: QRect) -> None:
    """
    Qt's 'void
    QNativeInterface::Private::QWaylandWindow::setParentControlGeometry(const
    QRect &parentAnchor)', an abstract method: a class built on
    QWaylandWindow writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html

    Parameters
    ----------

    parentAnchor : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """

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
    Qt's 'QNativeInterface::Private::QWaylandWindow::QWaylandWindow()': the
    class is abstract, so C++ cannot make one, and the Cute++ class does not
    fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QNativeInterface.Private.QWaylandWindow.__init__' has no cute "
        "function yet. Qt's "
        "'QNativeInterface::Private::QWaylandWindow::QWaylandWindow()': the "
        "class is abstract, so C++ cannot make one, and the Cute++ class "
        "does not fill in every function it leaves open.")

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

  @overload(int)
  @abstract
  def requestXdgActivationToken(self, serial: int) -> None:
    """
    Qt's 'void
    QNativeInterface::Private::QWaylandWindow::requestXdgActivationToken(uint
    serial)', an abstract method: a class built on QWaylandWindow writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html

    Parameters
    ----------

    serial : int
      Passed on as it is.
    """

  def surfaceCreated(self) -> None:
    """
    Calls Qt's 'void
    QNativeInterface::Private::QWaylandWindow::surfaceCreated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html
    """
    #  void QNativeInterface::Private::QWaylandWindow::surfaceCreated()
    self.uglySide.call(
        'ritual_ZN16QNativeInterface7Private14QWaylandWindow14surfaceCreate'
        'dEv',
    )

  def surfaceDestroyed(self) -> None:
    """
    Calls Qt's 'void
    QNativeInterface::Private::QWaylandWindow::surfaceDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html
    """
    #  void QNativeInterface::Private::QWaylandWindow::surfaceDestroyed()
    self.uglySide.call(
        'ritual_ZN16QNativeInterface7Private14QWaylandWindow16surfaceDestro'
        'yedEv',
    )

  def surfaceRoleCreated(self) -> None:
    """
    Calls Qt's 'void
    QNativeInterface::Private::QWaylandWindow::surfaceRoleCreated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html
    """
    #  void QNativeInterface::Private::QWaylandWindow::surfaceRoleCreated()
    self.uglySide.call(
        'ritual_ZN16QNativeInterface7Private14QWaylandWindow18surfaceRoleCr'
        'eatedEv',
    )

  def surfaceRoleDestroyed(self) -> None:
    """
    Calls Qt's 'void
    QNativeInterface::Private::QWaylandWindow::surfaceRoleDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html
    """
    #  void QNativeInterface::Private::QWaylandWindow::surfaceRoleDestroyed()
    self.uglySide.call(
        'ritual_ZN16QNativeInterface7Private14QWaylandWindow20surfaceRoleDe'
        'stroyedEv',
    )

  @overload(str)
  def xdgActivationTokenCreated(self, token: str) -> None:
    """
    Calls Qt's 'void
    QNativeInterface::Private::QWaylandWindow::xdgActivationTokenCreated(
    const QString &token)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html

    Parameters
    ----------

    token : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QNativeInterface::Private::QWaylandWindow::
    #      xdgActivationTokenCreated(const QString &token)
    self.uglySide.call(
        'ritual_ZN16QNativeInterface7Private14QWaylandWindow25xdgActivation'
        'TokenCreatedERK7QString',
        token,
    )

  def _surfaceRole(self) -> Optional[int]:
    """
    Gives the role of the window's Wayland surface, as Qt's 'std::any
    QNativeInterface::Private::QWaylandWindow::_surfaceRole() const': what
    the std::any holds, the address of a Wayland object. Written by hand,
    on the hand ritual 'ritual_cute_surface_role_held': a std::any gives
    what it holds only to one who names its type, and the ritual names
    each struct Qt's own Wayland code puts in it: 'wl_subsurface',
    'xdg_toplevel', 'xdg_popup', 'zwp_fullscreen_shell_v1',
    'wl_shell_surface', 'ivi_surface' and 'zqt_shell_surface_v1'. To ask
    for one struct by name, see 'surfaceRole'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qwaylandwindow.html

    Returns
    -------

    Optional[int]
      The address of the Wayland object, for Wayland's own functions;
      None where the std::any holds nothing, as for a window with no
      role yet.

    Raises
    ------

    TypeError
      The std::any holds a type none of those structs is, as a shell
      integration Qt did not write may put in it: Python cannot read it.
    """
    import ctypes
    held = ctypes.c_int(0)
    #  std::any QNativeInterface::Private::QWaylandWindow::_surfaceRole()
    #      const
    address = self.uglySide.call(
        'ritual_cute_surface_role_held', ctypes.addressof(held))
    if held.value < 0:
      info = """Qt's 'QNativeInterface::Private::QWaylandWindow::
      _surfaceRole' gave a std::any holding a type that is none of the
      Wayland structs Qt's own Wayland code gives, which Python cannot
      read."""
      raise TypeError(' '.join(info.split()))
    return address

  #  The Wayland structs Qt's own Wayland code gives as the role of a
  #  surface, which 'surfaceRole' takes by name (by hand, 2026-12-06).
  __surface_roles__ = ('wl_subsurface', 'xdg_toplevel', 'xdg_popup',
                       'zwp_fullscreen_shell_v1', 'wl_shell_surface')

  def surfaceRole(self, role: str) -> Optional[int]:
    """
    Gives the role of the window's Wayland surface, as Qt's template 'T
    *QNativeInterface::Private::QWaylandWindow::surfaceRole<T>() const':
    'surfaceRole<xdg_toplevel>()' is 'surfaceRole(\'xdg_toplevel\')'.
    Written by hand: T is a struct of Wayland's C, which Python has no
    class for, so it is named; the ritual asks Qt with that struct.

    Parameters
    ----------

    role : str
      The struct: 'wl_subsurface', 'xdg_toplevel', 'xdg_popup',
      'zwp_fullscreen_shell_v1' or 'wl_shell_surface', the roles Qt's own
      Wayland code gives.

    Returns
    -------

    Optional[int]
      The address of the Wayland object, for Wayland's own functions;
      None where the surface has no role of that struct, as Qt gives
      nullptr.

    Raises
    ------

    ValueError
      Qt's Wayland code gives no role of a struct of that name.
    """
    if role not in self.__surface_roles__:
      infoSpec = """Qt's Wayland code gives no surface role '%s'; it gives
      %s."""
      info = infoSpec % (role, ', '.join(self.__surface_roles__))
      raise ValueError(' '.join(info.split()))
    return self.uglySide.call('ritual_cute_surface_role', role.encode())
