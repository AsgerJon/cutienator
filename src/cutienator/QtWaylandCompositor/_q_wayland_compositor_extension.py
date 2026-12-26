"""
QWaylandCompositorExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandcompositorextension.h, Qt 6.12.0. Changes made
#  here are lost, save 'setExtensionContainer', written by hand on
#  2026-12-23, and '_findIn', by hand on 2026-12-26 (the ledger's P339), and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QWaylandObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QEvent, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandCompositorExtension(QWaylandObject):
  """
  The cute side of Qt's QWaylandCompositorExtension: a plain Python object
  standing in front of one C++ QWaylandCompositorExtension.

  It is built on the cute 'QWaylandObject', as Qt's
  QWaylandCompositorExtension is built on Qt's QWaylandObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandCompositorExtension that has a ritual and
  that Python can call so far, 8 names in all: 'metaObject', 'tr',
  'extensionContainer', 'setExtensionContainer', 'initialize',
  'isInitialized', 'extensionInterface', 'event'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandCompositorExtension::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QWaylandCompositorExtension::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QWaylandCompositorExtension::~QWaylandCompositorExtension()': the
    destructor: Python never removes a C++ QWaylandCompositorExtension.

  What has no ritual
  ------------------

  7 of the 20 functions Qt declares: 7 not a gap.

  What to expect
  --------------

  - The C++ QWaylandCompositorExtension is created by
    'QWaylandCompositorExtension(...)' at once, as Qt watches it from then
    on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QWaylandCompositorExtension.
  - Qt tells when it has removed the C++ QWaylandCompositorExtension. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - A class of a program built on QWaylandCompositorExtension writes a
    function of '__virtual_functions__' in the shape of the cute function of
    its name. Where Qt hands text as C has it, it is handed a 'str'; where Qt
    hands memory, an address as a whole number, bytes as 'bytes', or memory
    to fill as a memoryview for the call alone; a number Qt takes back
    through its address it gives back after its result. See
    'CuteMixin._turnHanded'.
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
    Calls Qt's 'QString QWaylandCompositorExtension::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandcompositorextension.html#tr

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
    #  QString QWaylandCompositorExtension::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN27QWaylandCompositorExtension2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CLASS METHODS    # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _findIn(cls, container: Optional[QWaylandObject]) -> Any:
    """
    Gives the extension of this class that 'container' has, or None. Written
    by hand on 2026-12-26: what 'findIn' of the class templates does that
    Qt's extensions are built on, as 'QWaylandXdgShell::findIn' (the ledger's
    P339). Only a class with an 'interfaceName' is asked.

    Raises
    ------

    TypeException
      'container' is no QWaylandObject and not None.
    """
    if container is None:
      return None
    if not isinstance(container, QWaylandObject):
      raise TypeException('container', container, QWaylandObject, NoneType)
    found = container.extension(cls.interfaceName())
    return found if isinstance(found, cls) else None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandCompositorExtension'

  #  What C++ makes a QWaylandCompositorExtension of, unasked, where a
  #  QWaylandCompositorExtension is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QWaylandCompositorExtension is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QWaylandObject',)

  #  A C++ QWaylandCompositorExtension Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandCompositorExtension'

  #  The functions Qt calls itself that QWaylandCompositorExtension is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'initialize': (
          ('_ZN27QWaylandCompositorExtension10initializeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'extensionInterface': (
          ('_ZNK27QWaylandCompositorExtension18extensionInterfaceEv',
           ('address', 'memory', ''),
           ()),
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
    Calls Qt's 'const QMetaObject *QWaylandCompositorExtension::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandcompositorextension.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandCompositorExtension::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK27QWaylandCompositorExtension10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def extensionContainer(self) -> Optional[QWaylandObject]:
    """
    Calls Qt's 'QWaylandObject
    *QWaylandCompositorExtension::extensionContainer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandcompositorextension.html

    Returns
    -------

    Optional[QWaylandObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandObject *QWaylandCompositorExtension::extensionContainer()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK27QWaylandCompositorExtension18extensionContainerEv',
    )
    return QWaylandObject._cuteAt(address)

  def isInitialized(self) -> bool:
    """
    Calls Qt's 'bool QWaylandCompositorExtension::isInitialized() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandcompositorextension.html#isInitialized
    """
    #  bool QWaylandCompositorExtension::isInitialized() const
    return self.uglySide.call(
        'ritual_ZNK27QWaylandCompositorExtension13isInitializedEv',
    )

  @AbstractCute
  def extensionInterface(self) -> Optional[int]:
    """
    Qt's 'const struct wl_interface
    *QWaylandCompositorExtension::extensionInterface() const', an abstract
    method: a class built on QWaylandCompositorExtension writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandcompositorextension.html

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QWaylandCompositorExtension, as 'super().extensionInterface()': Qt has
      no 'extensionInterface' of its own to run.
    """
    #  const struct wl_interface
    #      *QWaylandCompositorExtension::extensionInterface() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QWaylandCompositorExtension has no
      'extensionInterface' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK27QWaylandCompositorExtension18extensionInterfaceEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWaylandObject)
  @overload(NoneType)
  def setExtensionContainer(
      self,
      container: Optional[QWaylandObject],
  ) -> None:
    """
    Calls Qt's 'void
    QWaylandCompositorExtension::setExtensionContainer(QWaylandObject
    *container)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandcompositorextension.html

    Parameters
    ----------

    container : Optional[QWaylandObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    RuntimeError
      It is initialized, and so in the list of the container it has: that
      one would keep it there when it is gone.
    """
    #  void QWaylandCompositorExtension::setExtensionContainer(QWaylandObject
    #      *container)
    if QWaylandCompositorExtension.isInitialized(self):
      if QWaylandCompositorExtension.extensionContainer(self) is container:
        return
      info = """This extension is initialized already, and stays with the
        container it has"""
      raise RuntimeError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN27QWaylandCompositorExtension21setExtensionContainerEP14Q'
        'WaylandObject',
        self._addressOf(container),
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
    Calls Qt's 'QWaylandCompositorExtension::QWaylandCompositorExtension()'
    at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandcompositorextension.html
    """
    #  QWaylandCompositorExtension::QWaylandCompositorExtension()
    self._noteCreation(QWaylandCompositorExtension, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN27QWaylandCompositorExtensionC1Ev',
    ))

  @overload(QWaylandObject)
  @overload(NoneType)
  def __init__(self, container: Optional[QWaylandObject]) -> None:
    """
    Calls Qt's
    'QWaylandCompositorExtension::QWaylandCompositorExtension(QWaylandObject
    *container)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandcompositorextension.html

    Parameters
    ----------

    container : Optional[QWaylandObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QWaylandCompositorExtension::QWaylandCompositorExtension(
    #      QWaylandObject *container)
    self._noteCreation(QWaylandCompositorExtension, lambda: Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN27QWaylandCompositorExtensionC1EP14QWaylandObject',
        self._addressOf(container),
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
    Calls Qt's 'void QWaylandCompositorExtension::initialize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandcompositorextension.html#initialize
    """
    #  void QWaylandCompositorExtension::initialize()
    ritual = 'ritual_ZN27QWaylandCompositorExtension10initializeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QWaylandCompositorExtension10initializeEv'
    self.uglySide.call(ritual)

  @overload(QEvent)
  def event(self, event: QEvent) -> bool:
    """
    Calls Qt's 'bool QWaylandCompositorExtension::event(QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandcompositorextension.html#event

    Parameters
    ----------

    event : QEvent
      Passed on as the address of its C++ object.
    """
    #  bool QWaylandCompositorExtension::event(QEvent *event)
    ritual = 'ritual_ZN27QWaylandCompositorExtension5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QWaylandCompositorExtension5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))


#  Qt's 'QList<QWaylandCompositorExtension *>': the list of
#  QWaylandCompositorExtension, which 'QList[QWaylandCompositorExtension]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QWaylandCompositorExtension.
QList.createSpecialization(
    QWaylandCompositorExtension, 'address',
    make='ritual_list_make_QWaylandCompositorExtension_ptr',
    add='ritual_list_add_QWaylandCompositorExtension_ptr',
    size='ritual_list_size_QWaylandCompositorExtension_ptr',
    at='ritual_list_at_QWaylandCompositorExtension_ptr',
    drop='ritual_list_drop_QWaylandCompositorExtension_ptr',
)
