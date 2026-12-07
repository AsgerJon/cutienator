"""
Qt3DCore::QEntity binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/qentity.h, Qt 6.12.0. Changes made here are lost, save
#  'componentsOfType', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QEntity(Qt3DCore.QNode):
  """
  The cute side of Qt's Qt3DCore::QEntity: a plain Python object standing in
  front of one C++ Qt3DCore::QEntity.

  It is built on the cute 'Qt3DCore::QNode', as Qt's Qt3DCore::QEntity is
  built on Qt's Qt3DCore::QNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QEntity that has a ritual and that Python
  can call so far, 8 names in all: 'metaObject', 'tr', 'components',
  'addComponent', 'removeComponent', 'parentEntity', 'onParentChanged',
  'd_func'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DCore::QEntity::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int Qt3DCore::QEntity::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DCore::QEntity::~QEntity()': the destructor: Python never
    removes a C++ Qt3DCore::QEntity.
  - Qt's 'const QEntityPrivate *Qt3DCore::QEntity::d_func() const': takes in
    Python what 'QEntityPrivate *Qt3DCore::QEntity::d_func()' takes.

  What has no ritual
  ------------------

  3 of the 17 functions Qt declares: 2 not a gap; 1 a template.

  What to expect
  --------------

  - The C++ Qt3DCore::QEntity is created at the first use, not by
    'Qt3DCore::QEntity(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QEntity.
  - Qt tells when it has removed the C++ Qt3DCore::QEntity. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's template choosing a type at the call, 'componentsOfType', is written
    by hand, in Python: the type is an argument, as
    'componentsOfType<Qt3DCore::QTransform>()' is
    'componentsOfType(Qt3DCore.QTransform)'. It gives a list of Python, as
    'QObject.findChildren' does: Qt has a 'QList<T *>' only of the classes
    its own functions hand around.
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
    Calls Qt's 'QString Qt3DCore::QEntity::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qentity.html#tr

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
    #  QString Qt3DCore::QEntity::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore7QEntity2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QEntity'

  #  A C++ Qt3DCore::QEntity Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QEntity'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DCore::QEntity::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qentity.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DCore::QEntity::metaObject() const
    address = self.uglySide.call('ritual_ZNK8Qt3DCore7QEntity10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def components(self) -> QList[Qt3DCore.QComponent]:
    """
    Calls Qt's 'QComponentVector Qt3DCore::QEntity::components() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qentity.html#components

    Returns
    -------

    QList[Qt3DCore.QComponent]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QComponentVector Qt3DCore::QEntity::components() const
    address = self.uglySide.call('ritual_ZNK8Qt3DCore7QEntity10componentsEv')
    return QList[Qt3DCore.QComponent]._cuteOwning(address)

  def parentEntity(self) -> Optional[QEntity]:
    """
    Calls Qt's 'QEntity *Qt3DCore::QEntity::parentEntity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qentity.html#parentEntity

    Returns
    -------

    Optional[QEntity]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QEntity *Qt3DCore::QEntity::parentEntity() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore7QEntity12parentEntityEv',
    )
    return QEntity._cuteAt(address)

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
  @overload(Qt3DCore.QNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[Qt3DCore.QNode] = None) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::QEntity::QEntity(QNode
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qentity.html#QEntity

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DCore::QEntity::QEntity(QNode *parent)
    self._noteCreation(QEntity, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore7QEntityC1EPNS_5QNodeE',
        self._addressOf(parent),
    ))

  @overload(WAIT['Qt3DCore.QEntityPrivate'])
  @overload(WAIT['Qt3DCore.QEntityPrivate'], Qt3DCore.QNode)
  @overload(WAIT['Qt3DCore.QEntityPrivate'], NoneType)
  def __init__(
      self,
      dd: Qt3DCore.QEntityPrivate,
      parent: Optional[Qt3DCore.QNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::QEntity::QEntity(QEntityPrivate
    &dd, QNode *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qentity.html#QEntity

    Parameters
    ----------

    dd : Qt3DCore.QEntityPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DCore::QEntity::QEntity(QEntityPrivate &dd, QNode *parent)
    self._noteCreation(QEntity, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore7QEntityC1ERNS_14QEntityPrivateEPNS_5QNodeE',
        self._addressOf(dd), self._addressOf(parent),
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

  @overload(WAIT['Qt3DCore.QComponent'])
  @overload(NoneType)
  def addComponent(self, comp: Optional[Qt3DCore.QComponent]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QEntity::addComponent(QComponent *comp)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qentity.html#addComponent

    Parameters
    ----------

    comp : Optional[Qt3DCore.QComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QEntity::addComponent(QComponent *comp)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore7QEntity12addComponentEPNS_10QComponentE',
        self._addressOf(comp),
    )

  @overload(WAIT['Qt3DCore.QComponent'])
  @overload(NoneType)
  def removeComponent(self, comp: Optional[Qt3DCore.QComponent]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QEntity::removeComponent(QComponent *comp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qentity.html#removeComponent

    Parameters
    ----------

    comp : Optional[Qt3DCore.QComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QEntity::removeComponent(QComponent *comp)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore7QEntity15removeComponentEPNS_10QComponentE',
        self._addressOf(comp),
    )

  @overload(QObject)
  @overload(NoneType)
  def onParentChanged(self, a0: Optional[QObject]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QEntity::onParentChanged(QObject *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qentity.html#onParentChanged

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QEntity::onParentChanged(QObject *a0)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore7QEntity15onParentChangedEP7QObject',
        self._addressOf(a0, 'QObject'),
    )

  def d_func(self) -> Optional[Qt3DCore.QEntityPrivate]:
    """
    Calls Qt's 'QEntityPrivate *Qt3DCore::QEntity::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qentity.html#d_func

    Returns
    -------

    Optional[Qt3DCore.QEntityPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QEntityPrivate *Qt3DCore::QEntity::d_func()
    address = self.uglySide.call('ritual_ZN8Qt3DCore7QEntity6d_funcEv')
    return Qt3DCore.QEntityPrivate._cuteAt(address)

  @overload(type)
  def componentsOfType(self, cls: type) -> List[Any]:
    """
    Gives the components of the entity that are of a class, or of a class
    built on it, as Qt's template 'QList<T *>
    Qt3DCore::QEntity::componentsOfType<T>() const':
    'componentsOfType<Qt3DCore::QTransform>()' is
    'componentsOfType(Qt3DCore.QTransform)'. Written by hand, in Python,
    as Qt's: each of 'components()' that Qt's 'qobject_cast' gives as the
    class.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qentity.html#componentsOfType

    How a component is asked
    ------------------------

    - For a cute class: by the meta-object of the class, as 'qobject_cast'
      asks, 'component.metaObject().inherits(...)'. A component C++ made
      and Python has only as a QComponent so far is given as an object of
      the class asked for.
    - For a class of a program: by 'isinstance'. Only an object the
      program made is of such a class, and Python has it as that.

    Parameters
    ----------

    cls : type
      The class: a cute class of a QObject, as Qt3DCore.QTransform, or a
      class of a program built on one.

    Returns
    -------

    List[Any]
      The components, in the order 'components()' has them: a list of
      Python, as 'QObject.findChildren' gives, since Qt has a 'QList<T *>'
      only of the classes its own functions hand around.

    Raises
    ------

    TypeError
      'cls' is no class of a QObject, or a class of Qt that Qt does not
      mark Q_OBJECT: 'qobject_cast' refuses both when C++ is compiled.
    """
    if not issubclass(cls, QObject):
      infoSpec = """Qt's 'Qt3DCore::QEntity::componentsOfType' takes a
      class of a QObject, as Qt3DCore.QTransform, not '%s'."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    meta = None
    qtName = vars(cls).get('__qt_class__', None)
    if isinstance(qtName, str):
      from ..QtCore import QMetaObject
      meta = QMetaObject.staticMetaObject(cls)
      if meta.className() != qtName:
        infoSpec = """Qt's 'qobject_cast' takes a class Qt marks Q_OBJECT,
        which '%s' is not: its meta-object is that of '%s'."""
        info = infoSpec % (qtName, meta.className())
        raise TypeError(' '.join(info.split()))
    found = []
    for component in self.components():
      if meta is None:
        #  A class of a program: Python has each object of it as that.
        if isinstance(component, cls):
          found.append(component)
        continue
      #  'qobject_cast<T *>(component)', as Qt's 'QMetaObject::cast' asks.
      if not component.metaObject().inherits(meta):
        continue
      if not isinstance(component, cls):
        #  C++ made it, and Python did not find its class by the name
        #  Qt has for it: a new cute object of the class asked for.
        component = cls._cuteAnew(component.uglySide.getAddress())
      found.append(component)
    return found


#  Qt's 'QList<Qt3DCore::QEntity *>': the list of Qt3DCore::QEntity, which
#  'QList[QEntity]' gives. It is made here, so that there is one as soon as
#  there can be a Qt3DCore::QEntity.
QList.createSpecialization(
    QEntity, 'address',
    make='ritual_list_make_Qt3DCore__QEntity_ptr',
    add='ritual_list_add_Qt3DCore__QEntity_ptr',
    size='ritual_list_size_Qt3DCore__QEntity_ptr',
    at='ritual_list_at_Qt3DCore__QEntity_ptr',
    drop='ritual_list_drop_Qt3DCore__QEntity_ptr',
)
