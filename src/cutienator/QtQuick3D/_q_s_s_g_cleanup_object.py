"""
QSSGCleanupObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenemanager_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSSGCleanupObject to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


class QSSGCleanupObject(QObject):
  """
  The cute side of Qt's QSSGCleanupObject: a plain Python object standing in
  front of one C++ QSSGCleanupObject.

  It is built on the cute 'QObject', as Qt's QSSGCleanupObject is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGCleanupObject that has a ritual and that Python
  can call so far, 2 names in all: 'metaObject', 'cleanupResources'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QSSGCleanupObject that Python can
  read are attributes, 3 in all: 'm_rci', 'm_window',
  'm_resourceCleanupQueue'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSSGCleanupObject::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QSSGCleanupObject::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QSSGCleanupObject::~QSSGCleanupObject()': the destructor: Python
    never removes a C++ QSSGCleanupObject.
  - Qt's 'writes the data member std::shared_ptr<QSSGRenderContextInterface>
    QSSGCleanupObject::m_rci': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QPointer<QQuickWindow>
    QSSGCleanupObject::m_window': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 2 not a gap; 2 leans on
  'QSSGCleanupObject.

  What to expect
  --------------

  - The C++ QSSGCleanupObject is created at the first use, not by
    'QSSGCleanupObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGCleanupObject.
  - Qt tells when it has removed the C++ QSSGCleanupObject. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QSSGCleanupObject that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGCleanupObject'

  #  A C++ QSSGCleanupObject Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSSGCleanupObject'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGCleanupObject, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_rci = Field()
  m_window = Field()
  m_resourceCleanupQueue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rci.GET
  def _getM_rci(self) -> Optional[QSSGRenderContextInterface]:
    """
    Reads Qt's data member 'std::shared_ptr<QSSGRenderContextInterface>
    QSSGCleanupObject::m_rci'.
    """
    #  reads the data member std::shared_ptr<QSSGRenderContextInterface>
    #      QSSGCleanupObject::m_rci
    address = self.uglySide.call('ritual_get_17QSSGCleanupObject5m_rci')
    from ..QtQuick3DRuntimeRender import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteShared(
        address,
        'QtQuick3D',
        'QSSGCleanupObject__ssp_QSSGRenderContextInterface')

  @m_window.GET
  def _getM_window(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QPointer<QQuickWindow>
    QSSGCleanupObject::m_window'.
    """
    #  reads the data member QPointer<QQuickWindow>
    #      QSSGCleanupObject::m_window
    address = self.uglySide.call('ritual_get_17QSSGCleanupObject8m_window')
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @m_resourceCleanupQueue.GET
  def _getM_resourceCleanupQueue(self) -> QList[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QList<QSSGRenderGraphObject *>
    QSSGCleanupObject::m_resourceCleanupQueue' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGCleanupObject. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSSGRenderGraphObject *>
    #      QSSGCleanupObject::m_resourceCleanupQueue
    address = self.uglySide.call(
        'ritual_get_17QSSGCleanupObject22m_resourceCleanupQueue',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QList[QSSGRenderGraphObject]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSSGCleanupObject::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgcleanupobject.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSSGCleanupObject::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QSSGCleanupObject10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_resourceCleanupQueue.SET
  def _setM_resourceCleanupQueue(
      self,
      value: QList[QSSGRenderGraphObject],
  ) -> None:
    """
    Writes Qt's data member 'QList<QSSGRenderGraphObject *>
    QSSGCleanupObject::m_resourceCleanupQueue'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderGraphObject](value)
    if not isinstance(value, QList[QSSGRenderGraphObject]):
      raise TypeException(
          'm_resourceCleanupQueue', value, QList[QSSGRenderGraphObject])
    #  writes the data member QList<QSSGRenderGraphObject *>
    #      QSSGCleanupObject::m_resourceCleanupQueue
    self.uglySide.call(
        'ritual_set_17QSSGCleanupObject22m_resourceCleanupQueue',
        self._valueOf(value),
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
    Qt's 'QSSGCleanupObject::QSSGCleanupObject(std::
    shared_ptr<QSSGRenderContextInterface> rci, QList<QSSGRenderGraphObject
    *> resourceCleanupQueue, QQuickWindow *window)': leans on
    'QSSGCleanupObject::qt_metacall(QMetaObject::Call, int, void**)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QSSGCleanupObject.__init__' has no cute function yet. Qt's "
        "'QSSGCleanupObject::QSSGCleanupObject(std::shared_ptr<QSSGRenderCon"
        "textInterface> rci, QList<QSSGRenderGraphObject *> "
        "resourceCleanupQueue, QQuickWindow *window)': leans on "
        "'QSSGCleanupObject::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def cleanupResources(self) -> None:
    """
    Calls Qt's 'void QSSGCleanupObject::cleanupResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcleanupobject.html#cleanupResources
    """
    #  void QSSGCleanupObject::cleanupResources()
    self.uglySide.call('ritual_ZN17QSSGCleanupObject16cleanupResourcesEv')
