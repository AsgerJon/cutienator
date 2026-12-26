"""
QScxmlInvokableService binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/qscxmlinvokableservice.h, Qt 6.12.0. Changes made here are lost,
#  save 'postEvent', '_takeEvent', '__virtual_turns__', written by hand on
#  2026-12-26 (the ledger's P363), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QScxmlEvent, QScxmlInvokableServiceFactory
  from . import QScxmlStateMachine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QScxmlEvent = WAIT['QScxmlEvent']
  QScxmlInvokableServiceFactory = WAIT['QScxmlInvokableServiceFactory']
  QScxmlStateMachine = WAIT['QScxmlStateMachine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlInvokableService(QObject):
  """
  The cute side of Qt's QScxmlInvokableService: a plain Python object
  standing in front of one C++ QScxmlInvokableService.

  It is built on the cute 'QObject', as Qt's QScxmlInvokableService is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QScxmlInvokableService that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'tr',
  'parentStateMachine', 'start', 'id', 'name', 'postEvent'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QScxmlInvokableService::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QScxmlInvokableService::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 14 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QScxmlInvokableService is created by
    'QScxmlInvokableService(...)' at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QScxmlInvokableService.
  - Qt tells when it has removed the C++ QScxmlInvokableService. Every call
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
    Calls Qt's 'QString QScxmlInvokableService::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlinvokableservice.html#tr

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
    #  QString QScxmlInvokableService::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtScxml', 'ritual_ZN22QScxmlInvokableService2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlInvokableService'

  #  A C++ QScxmlInvokableService Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScxmlInvokableService'

  #  'postEvent' of a program is handed an event for good; see '_takeEvent'.
  __virtual_turns__ = {'postEvent': '_takeEvent'}

  #  The functions Qt calls itself that QScxmlInvokableService is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'start': (
          ('_ZN22QScxmlInvokableService5startEv',
           ('bool', 'number', ''),
           ()),
      ),
      'id': (
          ('_ZNK22QScxmlInvokableService2idEv',
           ('address', 'text', ''),
           ()),
      ),
      'name': (
          ('_ZNK22QScxmlInvokableService4nameEv',
           ('address', 'text', ''),
           ()),
      ),
      'postEvent': (
          ('_ZN22QScxmlInvokableService9postEventEP11QScxmlEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtScxml:QScxmlEvent'),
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
    Calls Qt's 'const QMetaObject *QScxmlInvokableService::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservice.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QScxmlInvokableService::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QScxmlInvokableService10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def parentStateMachine(self) -> Optional[QScxmlStateMachine]:
    """
    Calls Qt's 'QScxmlStateMachine
    *QScxmlInvokableService::parentStateMachine() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservice.html#parentStateMachine

    Returns
    -------

    Optional[QScxmlStateMachine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlStateMachine *QScxmlInvokableService::parentStateMachine() const
    address = self.uglySide.call(
        'ritual_ZNK22QScxmlInvokableService18parentStateMachineEv',
    )
    from . import QScxmlStateMachine
    return QScxmlStateMachine._cuteAt(address)

  @AbstractCute
  def id(self) -> str:
    """
    Qt's 'QString QScxmlInvokableService::id() const', an abstract method: a
    class built on QScxmlInvokableService writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlinvokableservice.html#id

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QScxmlInvokableService, as 'super().id()': Qt has no 'id' of its own to
      run.
    """
    #  QString QScxmlInvokableService::id() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlInvokableService has no 'id' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK22QScxmlInvokableService2idEv')

  @AbstractCute
  def name(self) -> str:
    """
    Qt's 'QString QScxmlInvokableService::name() const', an abstract method:
    a class built on QScxmlInvokableService writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlinvokableservice.html#name

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QScxmlInvokableService, as 'super().name()': Qt has no 'name' of its
      own to run.
    """
    #  QString QScxmlInvokableService::name() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlInvokableService has no 'name' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK22QScxmlInvokableService4nameEv')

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

  @overload(QScxmlStateMachine, QScxmlInvokableServiceFactory)
  @overload(QScxmlStateMachine, NoneType)
  @overload(NoneType, QScxmlInvokableServiceFactory)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      parentStateMachine: Optional[QScxmlStateMachine],
      parent: Optional[QScxmlInvokableServiceFactory],
  ) -> None:
    """
    Calls Qt's
    'QScxmlInvokableService::QScxmlInvokableService(QScxmlStateMachine
    *parentStateMachine, QScxmlInvokableServiceFactory *parent)' at once: Qt
    watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservice.html#QScxmlInvokableService

    Parameters
    ----------

    parentStateMachine : Optional[QScxmlStateMachine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QScxmlInvokableServiceFactory]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QScxmlInvokableService::QScxmlInvokableService(QScxmlStateMachine
    #      *parentStateMachine, QScxmlInvokableServiceFactory *parent)
    self._noteCreation(QScxmlInvokableService, lambda: Rituals.callFrom(
        'QtScxml',
        'ritual_ZN22QScxmlInvokableServiceC1EP18QScxmlStateMachineP29QScxml'
        'InvokableServiceFactory',
        self._addressOf(parentStateMachine), self._addressOf(parent),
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

  @AbstractCute
  def start(self) -> bool:
    """
    Qt's 'bool QScxmlInvokableService::start()', an abstract method: a class
    built on QScxmlInvokableService writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlinvokableservice.html#start

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QScxmlInvokableService, as 'super().start()': Qt has no 'start' of its
      own to run.
    """
    #  bool QScxmlInvokableService::start()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlInvokableService has no 'start' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZN22QScxmlInvokableService5startEv')

  @overload(QScxmlEvent)
  @AbstractCute
  def postEvent(self, event: QScxmlEvent) -> None:
    """
    Qt's 'void QScxmlInvokableService::postEvent(QScxmlEvent *event)', an
    abstract method: a class built on QScxmlInvokableService writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinvokableservice.html#postEvent

    Parameters
    ----------

    event : QScxmlEvent
      Qt is handed a copy, which it removes, and the event stays the
      program's own. The one Qt hands a class of a program is that program's
      (by hand on 2026-12-26, the ledger's P363).

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QScxmlInvokableService, as 'super().postEvent(event)': Qt has no
      'postEvent' of its own to run.
    """
    #  void QScxmlInvokableService::postEvent(QScxmlEvent *event)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlInvokableService has no 'postEvent' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    from . import QScxmlEvent
    self.uglySide.call(
        'ritual_ZN22QScxmlInvokableService9postEventEP11QScxmlEvent',
        self._giveAddress(QScxmlEvent(event)),
    )

  def _takeEvent(self, event: QScxmlEvent) -> None:
    """
    What Qt calls where a class of a program writes 'postEvent': the event
    was made for the service, which removes it in C++. So it goes with its
    cute object. Written by hand on 2026-12-26 (the ledger's P363).
    """
    event.uglySide.takeBack(type(event).__delete_ritual__)
    self._askVirtual('postEvent', event)


#  Qt's 'QList<QScxmlInvokableService *>': the list of
#  QScxmlInvokableService, which 'QList[QScxmlInvokableService]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QScxmlInvokableService.
QList.createSpecialization(
    QScxmlInvokableService, 'address',
    make='ritual_list_make_QScxmlInvokableService_ptr',
    add='ritual_list_add_QScxmlInvokableService_ptr',
    size='ritual_list_size_QScxmlInvokableService_ptr',
    at='ritual_list_at_QScxmlInvokableService_ptr',
    drop='ritual_list_drop_QScxmlInvokableService_ptr',
)
