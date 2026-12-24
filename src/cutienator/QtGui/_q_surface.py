"""
QSurface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qsurface.h, Qt 6.12.0. Changes made here are lost, save '__doc__',
#  written by hand on 2026-12-12, and 'surfaceHandle',
#  '__virtual_functions__' and '__virtual_left_out__', written by hand on
#  2026-12-14, and '__platform_side__', written by hand on 2026-12-15, and
#  'supportsOpenGL', written by hand on 2026-12-22, and '_cuteAnew', written
#  by hand on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QSize
  from . import QPlatformSurface, QSurfaceFormat


class QSurface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSurface: a plain Python object standing in front of
  one C++ QSurface.

  What exists
  -----------

  Every function of Qt's QSurface that has a ritual and that Python can call
  so far, 5 names in all: 'surfaceClass', 'format', 'surfaceType',
  'supportsOpenGL', 'size'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSurface that Python can read are
  attributes, 2 in all: 'm_type', 'm_reserved'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSurface::~QSurface()': the destructor: Python never removes a C++
    QSurface.
  - Qt's 'writes the data member QSurfacePrivate * QSurface::m_reserved': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QSurface is created at the first use, not by 'QSurface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSurface.
  - 'surfaceHandle' gives what Qt's platform has behind the surface, a
    QPlatformWindow or a QPlatformOffscreenSurface, two eldritch classes
    built on QPlatformSurface: Qt makes it and hands it out. A class of a
    program built on QSurface writes 'surfaceHandle' itself, and gives
    back the one of the QWindow or QOffscreenSurface it draws through, or
    None. Written by hand on 2026-12-14.
  """

  #  The enums Qt writes inside QSurface, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class SurfaceClass(CuteNum):
    """
    The enum 'QSurface::SurfaceClass' of Qt, with the 2 names Qt gives in it.
    """

    Window = Kee[int](0)
    Offscreen = Kee[int](1)

  class SurfaceType(CuteNum):
    """
    The enum 'QSurface::SurfaceType' of Qt, with the 7 names Qt gives in it.
    """

    RasterSurface = Kee[int](0)
    OpenGLSurface = Kee[int](1)
    RasterGLSurface = Kee[int](2)
    OpenVGSurface = Kee[int](3)
    VulkanSurface = Kee[int](4)
    MetalSurface = Kee[int](5)
    Direct3DSurface = Kee[int](6)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSurface'

  #  A C++ QSurface Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSurface'

  #  The functions Qt calls itself that QSurface is the first to declare and
  #  that cannot be handed to Python yet, each as Qt declares it. A class of
  #  a program that writes one of them anew is refused, since Qt would never
  #  call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {}

  #  The functions Qt calls itself that QSurface is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'format': (
          ('_ZNK8QSurface6formatEv',
           ('address', 'value', 'QtGui:QSurfaceFormat'),
           ()),
      ),
      'surfaceHandle': (
          ('_ZNK8QSurface13surfaceHandleEv',
           ('address', 'address', 'QtGui:QPlatformSurface'),
           ()),
      ),
      'surfaceType': (
          ('_ZNK8QSurface11surfaceTypeEv',
           ('int', 'enum', 'QtGui:QSurface.SurfaceType'),
           ()),
      ),
      'size': (
          ('_ZNK8QSurface4sizeEv',
           ('address', 'value', 'QtCore:QSize'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables
  #  What was made last for what Qt's platform has behind this surface, held
  #  weakly; see 'QPlatformSurface._cuteAt'.
  __platform_side__ = None  # type: Optional[object]

  #  Public Variables
  #  The data members of Qt's QSurface, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_type = Field()
  m_reserved = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> SurfaceClass:
    """
    Reads Qt's data member 'QSurface::SurfaceClass QSurface::m_type'.
    """
    #  reads the data member SurfaceClass QSurface::m_type
    return QSurface.SurfaceClass(self._callAs(
        'QSurface', 'ritual_get_8QSurface6m_type',
    ))

  @m_reserved.GET
  def _getM_reserved(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSurfacePrivate * QSurface::m_reserved'.
    """
    #  reads the data member QSurfacePrivate * QSurface::m_reserved
    return self._callAs('QSurface', 'ritual_get_8QSurface10m_reserved')

  def surfaceClass(self) -> SurfaceClass:
    """
    Calls Qt's 'SurfaceClass QSurface::surfaceClass() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurface.html#surfaceClass

    Returns
    -------

    SurfaceClass
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'SurfaceClass(number)'
      gives.
    """
    #  SurfaceClass QSurface::surfaceClass() const
    return QSurface.SurfaceClass(self._callAs(
        'QSurface', 'ritual_ZNK8QSurface12surfaceClassEv',
    ))

  def surfaceHandle(self) -> Optional[QPlatformSurface]:
    """
    Calls Qt's 'QPlatformSurface *QSurface::surfaceHandle() const'.
    Written by hand on 2026-12-14, on a ritual written by hand.

    Qt's own words: Qt documents the function as its own.

    Returns
    -------

    Optional[QPlatformSurface]
      The cute object standing for what Qt's platform has behind the
      surface, a QPlatformWindow or a QPlatformOffscreenSurface, or None
      where it has nothing yet, as a QWindow before its 'create()'. Qt owns
      it.

    For a class of a program built on QSurface that does not write
    'surfaceHandle' itself, this gives None: Qt leaves the function open,
    and the cute class has it give nothing. It is not declared abstract
    here, as 'format' is: the cute QWindow and QOffscreenSurface, built on
    this class, have Qt's own and write none in Python.
    """
    #  QPlatformSurface *QSurface::surfaceHandle() const
    address = self._callAs(
        'QSurface', 'ritual_cute_surface_surface_handle')
    from . import QPlatformSurface
    return QPlatformSurface._cuteAt(address)

  @AbstractCute
  def format(self) -> QSurfaceFormat:
    """
    Qt's 'QSurfaceFormat QSurface::format() const', an abstract method: a
    class built on QSurface writes it, and Qt calls what it wrote. No object
    is made of a class that leaves it unwritten; see 'AbstractCute'. Called
    on an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsurface.html#format

    Returns
    -------

    QSurfaceFormat
      A new cute QSurfaceFormat around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSurface, as
      'super().format()': Qt has no 'format' of its own to run.
    """
    #  QSurfaceFormat QSurface::format() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSurface has no 'format' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self._callAs('QSurface', 'ritual_ZNK8QSurface6formatEv')
    from . import QSurfaceFormat
    return QSurfaceFormat._cuteOwning(address)

  @AbstractCute
  def surfaceType(self) -> SurfaceType:
    """
    Qt's 'SurfaceType QSurface::surfaceType() const', an abstract method: a
    class built on QSurface writes it, and Qt calls what it wrote. No object
    is made of a class that leaves it unwritten; see 'AbstractCute'. Called
    on an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsurface.html#surfaceType

    Returns
    -------

    SurfaceType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'SurfaceType(number)'
      gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSurface, as
      'super().surfaceType()': Qt has no 'surfaceType' of its own to run.
    """
    #  SurfaceType QSurface::surfaceType() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSurface has no 'surfaceType' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QSurface.SurfaceType(self._callAs(
        'QSurface', 'ritual_ZNK8QSurface11surfaceTypeEv',
    ))

  def supportsOpenGL(self) -> bool:
    """
    Calls Qt's 'bool QSurface::supportsOpenGL() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsurface.html#supportsOpenGL

    Raises
    ------

    RuntimeError
      There is no QGuiApplication, which Qt asks without a look.
    """
    from . import QGuiApplication
    QGuiApplication._refuseMissing('QSurface::supportsOpenGL')
    #  bool QSurface::supportsOpenGL() const
    return self._callAs('QSurface', 'ritual_ZNK8QSurface14supportsOpenGLEv')

  @AbstractCute
  def size(self) -> QSize:
    """
    Qt's 'QSize QSurface::size() const', an abstract method: a class built on
    QSurface writes it, and Qt calls what it wrote. No object is made of a
    class that leaves it unwritten; see 'AbstractCute'. Called on an eldritch
    object, one Qt made of a class of its own that writes the method in C++,
    it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsurface.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSurface, as
      'super().size()': Qt has no 'size' of its own to run.
    """
    #  QSize QSurface::size() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSurface has no 'size' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self._callAs('QSurface', 'ritual_ZNK8QSurface4sizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(self, value: SurfaceClass) -> None:
    """
    Writes Qt's data member 'QSurface::SurfaceClass QSurface::m_type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSurface.SurfaceClass):
      raise TypeException('m_type', value, QSurface.SurfaceClass)
    #  writes the data member SurfaceClass QSurface::m_type
    self._callAs('QSurface', 'ritual_set_8QSurface6m_type', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(SurfaceClass)
  def __init__(self, type: SurfaceClass) -> None:
    """
    Notes what was given, for Qt's 'QSurface::QSurface(SurfaceClass type)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsurface.html#QSurface

    Parameters
    ----------

    type : SurfaceClass
      Passed on as its number.
    """
    #  QSurface::QSurface(SurfaceClass type)
    self._noteCreation(QSurface, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QSurfaceC1ENS_12SurfaceClassE', type.value,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteAnew(cls, address: int) -> Any:
    """
    Gives a new cute object for a surface C++ made or the program let go of:
    the QWindow or the QOffscreenSurface it is, which it tells as a QObject.
    Written by hand on 2026-12-24 (the ledger's P282).

    Parameters
    ----------

    address : int
      Where the QSurface is.
    """
    if cls is QSurface:
      thing = Rituals.callFrom(
          'QtGui', 'ritual_cute_object_of_surface', address)
      if thing is not None:
        from ..QtCore import QObject
        return QObject._cuteAt(thing)
    return super()._cuteAnew(address)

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
