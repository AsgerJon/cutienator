"""
QtTaskTree::QTaskTree binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost, save
#  'onStorageDone', 'onStorageSetup' and '_keepStorageHandler', written by
#  hand on 2026-12-14, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from .. import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTaskTree(QObject):
  """
  The cute side of Qt's QtTaskTree::QTaskTree: a plain Python object standing
  in front of one C++ QtTaskTree::QTaskTree.

  It is built on the cute 'QObject', as Qt's QtTaskTree::QTaskTree is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtTaskTree::QTaskTree that has a ritual and that
  Python can call so far, 16 names in all: 'metaObject', 'tr', 'setRecipe',
  'start', 'cancel', 'isRunning', 'runBlocking', 'asyncCount', 'taskCount',
  'progressMaximum', 'progressValue', 'started', 'done', 'asyncCountChanged',
  'progressValueChanged', 'event'. It can be made from Python, in 3 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtTaskTree::QTaskTree::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QtTaskTree::QTaskTree::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QtTaskTree::QTaskTree::~QTaskTree()': the destructor: Python never
    removes a C++ QtTaskTree::QTaskTree.
  - Qt's 'DoneWith QtTaskTree::QTaskTree::runBlocking(const QFuture<void>
    &future)': names 'QFuture<void>', which has no cute class yet.
  - Qt's 'DoneWith QtTaskTree::QTaskTree::runBlocking(const Group &recipe,
    const QFuture<void> &future)': names 'QFuture<void>', which has no cute
    class yet.

  What has no ritual
  ------------------

  8 of the 33 functions Qt declares: 5 not a gap; 3 a template. Of the
  templates, 'onStorageSetup' and 'onStorageDone' are written by hand, on
  a ritual each of 'qt_task_tree__storage.cpp'.

  What to expect
  --------------

  - The C++ QtTaskTree::QTaskTree is created at the first use, not by
    'QtTaskTree::QTaskTree(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::QTaskTree.
  - Qt tells when it has removed the C++ QtTaskTree::QTaskTree. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtTaskTree::QTaskTree that has no cute function yet,
    'wrapHandler', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  - 'onStorageSetup' and 'onStorageDone' take a 'QtTaskTree.Storage' and
    any callable of Python, which Qt has called with the object of Python
    the tree made for the storage. Written by hand.
  - Qt's QtTaskTree::QTaskTree has static functions beside functions of the
    object at 'runBlocking'. Through an object, as in C++, a call only a
    static function takes is handed to it, through the class.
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
    Calls Qt's 'QString QtTaskTree::QTaskTree::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-qtasktree.html#tr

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
    #  QString QtTaskTree::QTaskTree::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree9QTaskTree2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::QTaskTree'
  #  The signals Qt declares in QtTaskTree::QTaskTree, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'started', 'done', 'asyncCountChanged', 'progressValueChanged',
  )

  #  A C++ QtTaskTree::QTaskTree Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtTaskTree_QTaskTree'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QtTaskTree::QTaskTree::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtTaskTree::QTaskTree::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK10QtTaskTree9QTaskTree10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isRunning(self) -> bool:
    """
    Calls Qt's 'bool QtTaskTree::QTaskTree::isRunning() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#isRunning
    """
    #  bool QtTaskTree::QTaskTree::isRunning() const
    return self.uglySide.call('ritual_ZNK10QtTaskTree9QTaskTree9isRunningEv')

  def asyncCount(self) -> int:
    """
    Calls Qt's 'qsizetype QtTaskTree::QTaskTree::asyncCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#asyncCount
    """
    #  qsizetype QtTaskTree::QTaskTree::asyncCount() const
    return self.uglySide.call(
        'ritual_ZNK10QtTaskTree9QTaskTree10asyncCountEv',
    )

  def taskCount(self) -> int:
    """
    Calls Qt's 'qsizetype QtTaskTree::QTaskTree::taskCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#taskCount
    """
    #  qsizetype QtTaskTree::QTaskTree::taskCount() const
    return self.uglySide.call('ritual_ZNK10QtTaskTree9QTaskTree9taskCountEv')

  def progressMaximum(self) -> int:
    """
    Calls Qt's 'qsizetype QtTaskTree::QTaskTree::progressMaximum() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#progressMaximum
    """
    #  qsizetype QtTaskTree::QTaskTree::progressMaximum() const
    return self.uglySide.call(
        'ritual_ZNK10QtTaskTree9QTaskTree15progressMaximumEv',
    )

  def progressValue(self) -> int:
    """
    Calls Qt's 'qsizetype QtTaskTree::QTaskTree::progressValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#progressValue
    """
    #  qsizetype QtTaskTree::QTaskTree::progressValue() const
    return self.uglySide.call(
        'ritual_ZNK10QtTaskTree9QTaskTree13progressValueEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QtTaskTree.Group'])
  def setRecipe(self, recipe: QtTaskTree.Group) -> None:
    """
    Calls Qt's 'void QtTaskTree::QTaskTree::setRecipe(const Group &recipe)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#setRecipe

    Parameters
    ----------

    recipe : QtTaskTree.Group
      Passed on as a value: Qt reads the C++ QtTaskTree::Group, which stays
      Python's own.
    """
    #  void QtTaskTree::QTaskTree::setRecipe(const Group &recipe)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree9QTaskTree9setRecipeERKNS_5GroupE',
        self._valueOf(recipe),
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
    Calls Qt's 'QtTaskTree::QTaskTree::QTaskTree()' at once: Qt watches the
    object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#QTaskTree
    """
    #  QtTaskTree::QTaskTree::QTaskTree()
    self._noteCreation(QTaskTree, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree9QTaskTreeC1Ev',
    ))

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Calls Qt's 'QtTaskTree::QTaskTree::QTaskTree(QObject *parent)' at once:
    Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#QTaskTree

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QtTaskTree::QTaskTree::QTaskTree(QObject *parent)
    self._noteCreation(QTaskTree, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree9QTaskTreeC1EP7QObject',
        self._addressOf(parent),
    ))

  @overload(WAIT['QtTaskTree.Group'])
  @overload(WAIT['QtTaskTree.Group'], QObject)
  @overload(WAIT['QtTaskTree.Group'], NoneType)
  def __init__(
      self,
      recipe: QtTaskTree.Group,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QtTaskTree::QTaskTree::QTaskTree(const Group &recipe, QObject
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#QTaskTree

    Parameters
    ----------

    recipe : QtTaskTree.Group
      Passed on as a value: Qt reads the C++ QtTaskTree::Group, which stays
      Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QtTaskTree::QTaskTree::QTaskTree(const Group &recipe, QObject *parent)
    self._noteCreation(QTaskTree, lambda: Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTree9QTaskTreeC1ERKNS_5GroupEP7QObject',
        self._valueOf(recipe), self._addressOf(parent),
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

  def start(self) -> None:
    """
    Calls Qt's 'void QtTaskTree::QTaskTree::start()'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-qtasktree.html#start
    """
    #  void QtTaskTree::QTaskTree::start()
    self.uglySide.call('ritual_ZN10QtTaskTree9QTaskTree5startEv')

  def cancel(self) -> None:
    """
    Calls Qt's 'void QtTaskTree::QTaskTree::cancel()'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-qtasktree.html#cancel
    """
    #  void QtTaskTree::QTaskTree::cancel()
    self.uglySide.call('ritual_ZN10QtTaskTree9QTaskTree6cancelEv')

  @overload()
  def runBlocking(self) -> QtTaskTree.DoneWith:
    """
    Calls Qt's 'DoneWith QtTaskTree::QTaskTree::runBlocking()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#runBlocking

    Returns
    -------

    QtTaskTree.DoneWith
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtTaskTree.DoneWith(number)' gives.
    """
    #  DoneWith QtTaskTree::QTaskTree::runBlocking()
    return QtTaskTree.DoneWith(self.uglySide.call(
        'ritual_ZN10QtTaskTree9QTaskTree11runBlockingEv',
    ))

  @staticmethod
  @overload(WAIT['QtTaskTree.Group'])
  def runBlocking(recipe: QtTaskTree.Group) -> QtTaskTree.DoneWith:
    """
    Calls Qt's 'DoneWith QtTaskTree::QTaskTree::runBlocking(const Group
    &recipe)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#runBlocking

    Parameters
    ----------

    recipe : QtTaskTree.Group
      Passed on as a value: Qt reads the C++ QtTaskTree::Group, which stays
      Python's own.

    Returns
    -------

    QtTaskTree.DoneWith
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtTaskTree.DoneWith(number)' gives.
    """
    #  DoneWith QtTaskTree::QTaskTree::runBlocking(const Group &recipe)
    return QtTaskTree.DoneWith(Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTree9QTaskTree11runBlockingERKNS_5GroupE',
        CuteMixin._valueOf(recipe),
    ))

  @overload(WAIT['QtTaskTree.Group'])
  def runBlocking(
      self,
      *args: object,
      **kwargs: object,
  ) -> QtTaskTree.DoneWith:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QtTaskTree.QTaskTree.runBlocking(...)', which calls Qt's 'static
    DoneWith QtTaskTree::QTaskTree::runBlocking(const Group &recipe)'.
    """
    return QtTaskTree.QTaskTree.runBlocking(*args, **kwargs)

  def started(self) -> None:
    """
    Calls Qt's 'void QtTaskTree::QTaskTree::started()'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-qtasktree.html#started
    """
    #  void QtTaskTree::QTaskTree::started()
    self.uglySide.call('ritual_ZN10QtTaskTree9QTaskTree7startedEv')

  @overload(QtTaskTree.DoneWith)
  def done(self, result: QtTaskTree.DoneWith) -> None:
    """
    Calls Qt's 'void QtTaskTree::QTaskTree::done(QtTaskTree::DoneWith
    result)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-qtasktree.html#done

    Parameters
    ----------

    result : QtTaskTree.DoneWith
      Passed on as its number.
    """
    #  void QtTaskTree::QTaskTree::done(QtTaskTree::DoneWith result)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree9QTaskTree4doneENS_8DoneWithE', result.value,
    )

  @overload(int)
  def asyncCountChanged(self, count: int) -> None:
    """
    Calls Qt's 'void QtTaskTree::QTaskTree::asyncCountChanged(qsizetype
    count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#asyncCountChanged

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QtTaskTree::QTaskTree::asyncCountChanged(qsizetype count)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree9QTaskTree17asyncCountChangedEx', count,
    )

  @overload(int)
  def progressValueChanged(self, value: int) -> None:
    """
    Calls Qt's 'void QtTaskTree::QTaskTree::progressValueChanged(qsizetype
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#progressValueChanged

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QtTaskTree::QTaskTree::progressValueChanged(qsizetype value)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree9QTaskTree20progressValueChangedEx', value,
    )

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QtTaskTree::QTaskTree::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-qtasktree.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QtTaskTree::QTaskTree::event(QEvent *event)
    ritual = 'ritual_ZN10QtTaskTree9QTaskTree5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QtTaskTree9QTaskTree5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  @overload(WAIT['QtTaskTree.Storage'], Callable)
  def onStorageDone(
      self,
      storage: QtTaskTree.Storage,
      handler: Callable,
  ) -> None:
    """
    Calls Qt's 'template <typename StorageStruct, typename Handler> void
    QtTaskTree::QTaskTree::onStorageDone(const Storage<StorageStruct>
    &storage, Handler &&handler)'. Written by hand on 2026-12-14 (a stub
    before), with 'QtTaskTree.Storage': a ritual written by hand runs Qt's
    template with a functor of C++ that calls the handler.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#onStorageDone

    Qt calls the handler as the tree is about to remove the object it
    made for the storage, when the group holding the storage is done: the
    place to read what the tasks left there. The tree keeps the handler,
    and Python holds it as long as the tree does. What the handler raises
    is raised where Python next comes back from Qt.

    Parameters
    ----------

    storage : QtTaskTree.Storage
      Passed on as a value: Qt reads the C++ storage, which stays Python's
      own.

    handler : Callable
      Called with the object of Python the tree made for the storage, as
      C++'s handler is handed 'const StorageStruct &'.
    """
    #  void QtTaskTree::QTaskTree::onStorageDone<StorageStruct,
    #      Handler>(const Storage<StorageStruct> &storage, Handler &&handler)
    self._keepStorageHandler('ritual_cute_on_storage_done', storage, handler)

  @overload(WAIT['QtTaskTree.Storage'], Callable)
  def onStorageSetup(
      self,
      storage: QtTaskTree.Storage,
      handler: Callable,
  ) -> None:
    """
    Calls Qt's 'template <typename StorageStruct, typename Handler> void
    QtTaskTree::QTaskTree::onStorageSetup(const Storage<StorageStruct>
    &storage, Handler &&handler)'. Written by hand on 2026-12-14 (a stub
    before), with 'QtTaskTree.Storage': a ritual written by hand runs Qt's
    template with a functor of C++ that calls the handler.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qtasktree.html#onStorageSetup

    Qt calls the handler as the tree has made the object for the storage,
    when it starts running the group holding the storage and before any
    task of it: the place to put in what the tasks are to find. The tree
    keeps the handler, and Python holds it as long as the tree does. What
    the handler raises is raised where Python next comes back from Qt.

    Parameters
    ----------

    storage : QtTaskTree.Storage
      Passed on as a value: Qt reads the C++ storage, which stays Python's
      own.

    handler : Callable
      Called with the object of Python the tree made for the storage, as
      C++'s handler is handed 'StorageStruct &'.
    """
    #  void QtTaskTree::QTaskTree::onStorageSetup<StorageStruct,
    #      Handler>(const Storage<StorageStruct> &storage, Handler &&handler)
    self._keepStorageHandler(
        'ritual_cute_on_storage_setup', storage, handler)

  def _keepStorageHandler(
      self,
      ritual: str,
      storage: QtTaskTree.Storage,
      handler: Callable,
  ) -> None:
    """Hands Qt a handler of a storage to keep, for 'onStorageSetup' and
    'onStorageDone': Qt calls it with the key of the object of Python the
    tree made, and the handler is called with that object. Written by
    hand on 2026-12-14; see 'ExecutableItem._keepForQt'."""
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    objectOf = QtTaskTree.Storage._objectOf
    QtTaskTree.ExecutableItem._keepForQt(
        ritual, lambda key: handler(objectOf(key)), None,
        (None, ctypes.c_void_p), self.uglySide.getAddress(),
        self._valueOf(storage))

  @staticmethod
  def wrapHandler(*__, **_) -> Never:
    """
    Qt's 'QtTaskTree::QTaskTree::wrapHandler': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QtTaskTree.QTaskTree.wrapHandler' has no cute function yet. Qt's "
        "'QtTaskTree::QTaskTree::wrapHandler': a template: a pattern and no "
        "single function.")
