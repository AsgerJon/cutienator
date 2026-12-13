"""
QDesignerMetaDataBaseInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/abstractmetadatabase.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QDesignerFormEditorInterface
  from . import QDesignerMetaDataBaseItemInterface

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesignerMetaDataBaseInterface(QObject):
  """
  The cute side of Qt's QDesignerMetaDataBaseInterface: a plain Python object
  standing in front of one C++ QDesignerMetaDataBaseInterface.

  It is built on the cute 'QObject', as Qt's QDesignerMetaDataBaseInterface
  is built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDesignerMetaDataBaseInterface that has a ritual and
  that Python can call so far, 8 names in all: 'metaObject', 'tr', 'item',
  'add', 'remove', 'objects', 'core', 'changed'. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDesignerMetaDataBaseInterface::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QDesignerMetaDataBaseInterface::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QDesignerMetaDataBaseInterface::~QDesignerMetaDataBaseInterface()':
    the destructor: Python never removes a C++
    QDesignerMetaDataBaseInterface.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QDesignerMetaDataBaseInterface is created by
    'QDesignerMetaDataBaseInterface(...)' at once, as Qt watches it from then
    on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerMetaDataBaseInterface.
  - Qt tells when it has removed the C++ QDesignerMetaDataBaseInterface.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QDesignerMetaDataBaseInterface::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseinterface.html#tr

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
    #  QString QDesignerMetaDataBaseInterface::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtDesigner', 'ritual_ZN30QDesignerMetaDataBaseInterface2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerMetaDataBaseInterface'
  #  The signals Qt declares in QDesignerMetaDataBaseInterface, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('changed',)

  #  A C++ QDesignerMetaDataBaseInterface Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerMetaDataBaseInterface'

  #  The functions Qt calls itself that QDesignerMetaDataBaseInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'item': (
          ('_ZNK30QDesignerMetaDataBaseInterface4itemEP7QObject',
           ('address', 'address',
            'QtDesigner:QDesignerMetaDataBaseItemInterface'),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'add': (
          ('_ZN30QDesignerMetaDataBaseInterface3addEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'remove': (
          ('_ZN30QDesignerMetaDataBaseInterface6removeEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'objects': (
          ('_ZNK30QDesignerMetaDataBaseInterface7objectsEv',
           ('address', 'list', 'QList|QtCore:QObject'),
           ()),
      ),
      'core': (
          ('_ZNK30QDesignerMetaDataBaseInterface4coreEv',
           ('address', 'address', 'QtDesigner:QDesignerFormEditorInterface'),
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
    Calls Qt's 'const QMetaObject
    *QDesignerMetaDataBaseInterface::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseinterface.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDesignerMetaDataBaseInterface::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK30QDesignerMetaDataBaseInterface10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  @AbstractCute
  def item(
      self,
      object: Optional[QObject],
  ) -> Optional[QDesignerMetaDataBaseItemInterface]:
    """
    Qt's 'QDesignerMetaDataBaseItemInterface
    *QDesignerMetaDataBaseInterface::item(QObject *object) const', an
    abstract method: a class built on QDesignerMetaDataBaseInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseinterface.html#item

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QDesignerMetaDataBaseItemInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerMetaDataBaseInterface, as 'super().item(object)': Qt has no
      'item' of its own to run.
    """
    #  QDesignerMetaDataBaseItemInterface
    #      *QDesignerMetaDataBaseInterface::item(QObject *object) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerMetaDataBaseInterface has no 'item' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK30QDesignerMetaDataBaseInterface4itemEP7QObject',
        self._addressOf(object),
    )
    from . import QDesignerMetaDataBaseItemInterface
    return QDesignerMetaDataBaseItemInterface._cuteAt(address)

  @AbstractCute
  def objects(self) -> QList[QObject]:
    """
    Qt's 'QList<QObject *> QDesignerMetaDataBaseInterface::objects() const',
    an abstract method: a class built on QDesignerMetaDataBaseInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseinterface.html#objects

    Returns
    -------

    QList[QObject]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerMetaDataBaseInterface, as 'super().objects()': Qt has no
      'objects' of its own to run.
    """
    #  QList<QObject *> QDesignerMetaDataBaseInterface::objects() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerMetaDataBaseInterface has no 'objects'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK30QDesignerMetaDataBaseInterface7objectsEv',
    )
    return QList[QObject]._cuteOwning(address)

  @AbstractCute
  def core(self) -> Optional[QDesignerFormEditorInterface]:
    """
    Qt's 'QDesignerFormEditorInterface
    *QDesignerMetaDataBaseInterface::core() const', an abstract method: a
    class built on QDesignerMetaDataBaseInterface writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseinterface.html#core

    Returns
    -------

    Optional[QDesignerFormEditorInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerMetaDataBaseInterface, as 'super().core()': Qt has no 'core'
      of its own to run.
    """
    #  QDesignerFormEditorInterface *QDesignerMetaDataBaseInterface::core()
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerMetaDataBaseInterface has no 'core' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK30QDesignerMetaDataBaseInterface4coreEv',
    )
    from . import QDesignerFormEditorInterface
    return QDesignerFormEditorInterface._cuteAt(address)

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
    'QDesignerMetaDataBaseInterface::QDesignerMetaDataBaseInterface(QObject
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseinterface.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QDesignerMetaDataBaseInterface::QDesignerMetaDataBaseInterface(QObject
    #      *parent)
    self._noteCreation(
        QDesignerMetaDataBaseInterface, lambda: Rituals.callFrom(
            'QtDesigner',
            'ritual_ZN30QDesignerMetaDataBaseInterfaceC1EP7QObject',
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

  @overload(QObject)
  @overload(NoneType)
  @AbstractCute
  def add(self, object: Optional[QObject]) -> None:
    """
    Qt's 'void QDesignerMetaDataBaseInterface::add(QObject *object)', an
    abstract method: a class built on QDesignerMetaDataBaseInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseinterface.html#add

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerMetaDataBaseInterface, as 'super().add(object)': Qt has no
      'add' of its own to run.
    """
    #  void QDesignerMetaDataBaseInterface::add(QObject *object)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerMetaDataBaseInterface has no 'add' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN30QDesignerMetaDataBaseInterface3addEP7QObject',
        self._addressOf(object),
    )

  @overload(QObject)
  @overload(NoneType)
  @AbstractCute
  def remove(self, object: Optional[QObject]) -> None:
    """
    Qt's 'void QDesignerMetaDataBaseInterface::remove(QObject *object)', an
    abstract method: a class built on QDesignerMetaDataBaseInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseinterface.html#remove

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerMetaDataBaseInterface, as 'super().remove(object)': Qt has no
      'remove' of its own to run.
    """
    #  void QDesignerMetaDataBaseInterface::remove(QObject *object)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerMetaDataBaseInterface has no 'remove' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN30QDesignerMetaDataBaseInterface6removeEP7QObject',
        self._addressOf(object),
    )

  def changed(self) -> None:
    """
    Calls Qt's 'void QDesignerMetaDataBaseInterface::changed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignermetadatabaseinterface.html#changed
    """
    #  void QDesignerMetaDataBaseInterface::changed()
    self.uglySide.call('ritual_ZN30QDesignerMetaDataBaseInterface7changedEv')
