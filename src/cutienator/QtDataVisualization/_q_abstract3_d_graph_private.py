"""
QAbstract3DGraphPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qabstract3dgraph_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QAbstract3DGraphPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import Abstract3DController, QAbstract3DAxis
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Abstract3DController = WAIT['Abstract3DController']
  QAbstract3DAxis = WAIT['QtDataVisualization:QAbstract3DAxis']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstract3DGraphPrivate(QObject):
  """
  The cute side of Qt's QAbstract3DGraphPrivate: a plain Python object
  standing in front of one C++ QAbstract3DGraphPrivate.

  It is built on the cute 'QObject', as Qt's QAbstract3DGraphPrivate is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstract3DGraphPrivate that has a ritual and that
  Python can call so far, 9 names in all: 'metaObject',
  'setVisualController', 'handleDevicePixelRatioChange', 'render',
  'renderLater', 'renderNow', 'handleAxisXChanged', 'handleAxisYChanged',
  'handleAxisZChanged'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QAbstract3DGraphPrivate that Python can read are attributes, 7 in all:
  'q_ptr', 'm_updatePending', 'm_context', 'm_visualController',
  'm_devicePixelRatio', 'm_offscreenSurface', 'm_initialized'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstract3DGraphPrivate::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QAbstract3DGraphPrivate::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstract3DGraphPrivate::~QAbstract3DGraphPrivate()': the
    destructor: Python never removes a C++ QAbstract3DGraphPrivate.

  What has no ritual
  ------------------

  5 of the 17 functions Qt declares: 2 not a gap; 2 leans on
  'QAbstract3DGraphPrivate; 1 leans on 'Utils.

  What to expect
  --------------

  - The C++ QAbstract3DGraphPrivate is created at the first use, not by
    'QAbstract3DGraphPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstract3DGraphPrivate.
  - Qt tells when it has removed the C++ QAbstract3DGraphPrivate. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QAbstract3DGraphPrivate that has no cute function yet,
    '__init__', 'renderToImage', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstract3DGraphPrivate'

  #  A C++ QAbstract3DGraphPrivate Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstract3DGraphPrivate'

  #  The functions Qt calls itself that QAbstract3DGraphPrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'handleAxisXChanged': (
          ('_ZN23QAbstract3DGraphPrivate18handleAxisXChangedEP15QAbstract3D'
           'Axis',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:QAbstract3DAxis'),
           )),
      ),
      'handleAxisYChanged': (
          ('_ZN23QAbstract3DGraphPrivate18handleAxisYChangedEP15QAbstract3D'
           'Axis',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:QAbstract3DAxis'),
           )),
      ),
      'handleAxisZChanged': (
          ('_ZN23QAbstract3DGraphPrivate18handleAxisZChangedEP15QAbstract3D'
           'Axis',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtDataVisualization:QAbstract3DAxis'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstract3DGraphPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_updatePending = Field()
  m_context = Field()
  m_visualController = Field()
  m_devicePixelRatio = Field()
  m_offscreenSurface = Field()
  m_initialized = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QAbstract3DGraph]:
    """
    Reads Qt's data member 'QAbstract3DGraph *
    QAbstract3DGraphPrivate::q_ptr'.
    """
    #  reads the data member QAbstract3DGraph *
    #      QAbstract3DGraphPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_23QAbstract3DGraphPrivate5q_ptr',
    )
    from . import QAbstract3DGraph
    return QAbstract3DGraph._cuteAt(address)

  @m_updatePending.GET
  def _getM_updatePending(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstract3DGraphPrivate::m_updatePending'.
    """
    #  reads the data member bool QAbstract3DGraphPrivate::m_updatePending
    return self.uglySide.call(
        'ritual_get_23QAbstract3DGraphPrivate15m_updatePending',
    )

  @m_context.GET
  def _getM_context(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext *
    QAbstract3DGraphPrivate::m_context'.
    """
    #  reads the data member QOpenGLContext *
    #      QAbstract3DGraphPrivate::m_context
    address = self.uglySide.call(
        'ritual_get_23QAbstract3DGraphPrivate9m_context',
    )
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @m_visualController.GET
  def _getM_visualController(self) -> Optional[Abstract3DController]:
    """
    Reads Qt's data member 'Abstract3DController *
    QAbstract3DGraphPrivate::m_visualController'.
    """
    #  reads the data member Abstract3DController *
    #      QAbstract3DGraphPrivate::m_visualController
    address = self.uglySide.call(
        'ritual_get_23QAbstract3DGraphPrivate18m_visualController',
    )
    from . import Abstract3DController
    return Abstract3DController._cuteAt(address)

  @m_devicePixelRatio.GET
  def _getM_devicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'float
    QAbstract3DGraphPrivate::m_devicePixelRatio'.
    """
    #  reads the data member float
    #      QAbstract3DGraphPrivate::m_devicePixelRatio
    return self.uglySide.call(
        'ritual_get_23QAbstract3DGraphPrivate18m_devicePixelRatio',
    )

  @m_offscreenSurface.GET
  def _getM_offscreenSurface(self) -> Optional[QOffscreenSurface]:
    """
    Reads Qt's data member 'QOffscreenSurface *
    QAbstract3DGraphPrivate::m_offscreenSurface'.
    """
    #  reads the data member QOffscreenSurface *
    #      QAbstract3DGraphPrivate::m_offscreenSurface
    address = self.uglySide.call(
        'ritual_get_23QAbstract3DGraphPrivate18m_offscreenSurface',
    )
    from ..QtGui import QOffscreenSurface
    return QOffscreenSurface._cuteAt(address)

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstract3DGraphPrivate::m_initialized'.
    """
    #  reads the data member bool QAbstract3DGraphPrivate::m_initialized
    return self.uglySide.call(
        'ritual_get_23QAbstract3DGraphPrivate13m_initialized',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstract3DGraphPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dgraphprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstract3DGraphPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QAbstract3DGraphPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QAbstract3DGraph) -> None:
    """
    Writes Qt's data member 'QAbstract3DGraph *
    QAbstract3DGraphPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAbstract3DGraph
    if not isinstance(value, (QAbstract3DGraph, NoneType)):
      raise TypeException('q_ptr', value, QAbstract3DGraph, NoneType)
    #  writes the data member QAbstract3DGraph *
    #      QAbstract3DGraphPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_23QAbstract3DGraphPrivate5q_ptr', self._addressOf(value),
    )

  @m_updatePending.SET
  def _setM_updatePending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstract3DGraphPrivate::m_updatePending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_updatePending', value, bool)
    #  writes the data member bool QAbstract3DGraphPrivate::m_updatePending
    self.uglySide.call(
        'ritual_set_23QAbstract3DGraphPrivate15m_updatePending', value,
    )

  @m_context.SET
  def _setM_context(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext *
    QAbstract3DGraphPrivate::m_context'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException('m_context', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext *
    #      QAbstract3DGraphPrivate::m_context
    self.uglySide.call(
        'ritual_set_23QAbstract3DGraphPrivate9m_context',
        self._addressOf(value),
    )

  @m_visualController.SET
  def _setM_visualController(self, value: Abstract3DController) -> None:
    """
    Writes Qt's data member 'Abstract3DController *
    QAbstract3DGraphPrivate::m_visualController'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import Abstract3DController
    if not isinstance(value, (Abstract3DController, NoneType)):
      raise TypeException(
          'm_visualController', value, Abstract3DController, NoneType)
    #  writes the data member Abstract3DController *
    #      QAbstract3DGraphPrivate::m_visualController
    self.uglySide.call(
        'ritual_set_23QAbstract3DGraphPrivate18m_visualController',
        self._addressOf(value),
    )

  @m_devicePixelRatio.SET
  def _setM_devicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QAbstract3DGraphPrivate::m_devicePixelRatio'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_devicePixelRatio', value, int, float)
    #  writes the data member float
    #      QAbstract3DGraphPrivate::m_devicePixelRatio
    self.uglySide.call(
        'ritual_set_23QAbstract3DGraphPrivate18m_devicePixelRatio', value,
    )

  @m_offscreenSurface.SET
  def _setM_offscreenSurface(self, value: QOffscreenSurface) -> None:
    """
    Writes Qt's data member 'QOffscreenSurface *
    QAbstract3DGraphPrivate::m_offscreenSurface'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QOffscreenSurface
    if not isinstance(value, (QOffscreenSurface, NoneType)):
      raise TypeException(
          'm_offscreenSurface', value, QOffscreenSurface, NoneType)
    #  writes the data member QOffscreenSurface *
    #      QAbstract3DGraphPrivate::m_offscreenSurface
    self.uglySide.call(
        'ritual_set_23QAbstract3DGraphPrivate18m_offscreenSurface',
        self._addressOf(value),
    )

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstract3DGraphPrivate::m_initialized'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool QAbstract3DGraphPrivate::m_initialized
    self.uglySide.call(
        'ritual_set_23QAbstract3DGraphPrivate13m_initialized', value,
    )

  @overload(Abstract3DController)
  @overload(NoneType)
  def setVisualController(
      self,
      controller: Optional[Abstract3DController],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstract3DGraphPrivate::setVisualController(Abstract3DController
    *controller)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dgraphprivate.html#setVisualController

    Parameters
    ----------

    controller : Optional[Abstract3DController]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstract3DGraphPrivate::setVisualController(Abstract3DController
    #      *controller)
    self.uglySide.call(
        'ritual_ZN23QAbstract3DGraphPrivate19setVisualControllerEP20Abstrac'
        't3DController',
        self._addressOf(controller),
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
    Qt's 'QAbstract3DGraphPrivate::QAbstract3DGraphPrivate(QAbstract3DGraph
    *q)': leans on 'QAbstract3DGraphPrivate::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstract3DGraphPrivate.__init__' has no cute function yet. Qt's "
        "'QAbstract3DGraphPrivate::QAbstract3DGraphPrivate(QAbstract3DGraph "
        "*q)': leans on "
        "'QAbstract3DGraphPrivate::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def handleDevicePixelRatioChange(self) -> None:
    """
    Calls Qt's 'void
    QAbstract3DGraphPrivate::handleDevicePixelRatioChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dgraphprivate.html
    """
    #  void QAbstract3DGraphPrivate::handleDevicePixelRatioChange()
    self.uglySide.call(
        'ritual_ZN23QAbstract3DGraphPrivate28handleDevicePixelRatioChangeEv',
    )

  def render(self) -> None:
    """
    Calls Qt's 'void QAbstract3DGraphPrivate::render()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dgraphprivate.html#render
    """
    #  void QAbstract3DGraphPrivate::render()
    self.uglySide.call('ritual_ZN23QAbstract3DGraphPrivate6renderEv')

  def renderLater(self) -> None:
    """
    Calls Qt's 'void QAbstract3DGraphPrivate::renderLater()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dgraphprivate.html#renderLater
    """
    #  void QAbstract3DGraphPrivate::renderLater()
    self.uglySide.call('ritual_ZN23QAbstract3DGraphPrivate11renderLaterEv')

  def renderNow(self) -> None:
    """
    Calls Qt's 'void QAbstract3DGraphPrivate::renderNow()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dgraphprivate.html#renderNow
    """
    #  void QAbstract3DGraphPrivate::renderNow()
    self.uglySide.call('ritual_ZN23QAbstract3DGraphPrivate9renderNowEv')

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleAxisXChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void
    QAbstract3DGraphPrivate::handleAxisXChanged(QAbstract3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dgraphprivate.html#handleAxisXChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstract3DGraphPrivate::handleAxisXChanged(QAbstract3DAxis
    #      *axis)
    self.uglySide.call(
        'ritual_ZN23QAbstract3DGraphPrivate18handleAxisXChangedEP15QAbstrac'
        't3DAxis',
        self._addressOf(axis),
    )

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleAxisYChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void
    QAbstract3DGraphPrivate::handleAxisYChanged(QAbstract3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dgraphprivate.html#handleAxisYChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstract3DGraphPrivate::handleAxisYChanged(QAbstract3DAxis
    #      *axis)
    self.uglySide.call(
        'ritual_ZN23QAbstract3DGraphPrivate18handleAxisYChangedEP15QAbstrac'
        't3DAxis',
        self._addressOf(axis),
    )

  @overload(QAbstract3DAxis)
  @overload(NoneType)
  def handleAxisZChanged(self, axis: Optional[QAbstract3DAxis]) -> None:
    """
    Calls Qt's 'void
    QAbstract3DGraphPrivate::handleAxisZChanged(QAbstract3DAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dgraphprivate.html#handleAxisZChanged

    Parameters
    ----------

    axis : Optional[QAbstract3DAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstract3DGraphPrivate::handleAxisZChanged(QAbstract3DAxis
    #      *axis)
    self.uglySide.call(
        'ritual_ZN23QAbstract3DGraphPrivate18handleAxisZChangedEP15QAbstrac'
        't3DAxis',
        self._addressOf(axis),
    )

  @staticmethod
  def renderToImage(*__, **_) -> Never:
    """
    Qt's 'QImage QAbstract3DGraphPrivate::renderToImage(int msaaSamples,
    const QSize &imageSize)': leans on 'Utils::isOpenGLES()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QAbstract3DGraphPrivate.renderToImage' has no cute function yet. "
        "Qt's 'QImage QAbstract3DGraphPrivate::renderToImage(int "
        "msaaSamples, const QSize &imageSize)': leans on "
        "'Utils::isOpenGLES()', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")
