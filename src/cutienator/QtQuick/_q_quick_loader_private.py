"""
QQuickLoaderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickloader_p_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickLoaderPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtQml import QQmlIncubator
from . import QQuickImplicitSizeItemPrivate, QQuickLoader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QRectF
  from . import QQuickGeometryChange, QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickLoaderPrivate(QQuickImplicitSizeItemPrivate):
  """
  The cute side of Qt's QQuickLoaderPrivate: a plain Python object standing
  in front of one C++ QQuickLoaderPrivate.

  It is built on the cute 'QQuickImplicitSizeItemPrivate', as Qt's
  QQuickLoaderPrivate is built on Qt's QQuickImplicitSizeItemPrivate, and has
  everything that class has. Qt's QQuickLoaderPrivate is built on Qt's
  QSafeQuickItemChangeListener<QQuickLoaderPrivate> as well, which is not
  reflected.

  What exists
  -----------

  Every function of Qt's QQuickLoaderPrivate that has a ritual and that
  Python can call so far, 16 names in all: 'q_func', 'itemGeometryChanged',
  'itemImplicitWidthChanged', 'itemImplicitHeightChanged', 'clear', 'load',
  'incubatorStateChanged', 'setInitialState', 'disposeInitialPropertyValues',
  'computeStatus', 'updateStatus', 'createComponent', 'getImplicitWidth',
  'getImplicitHeight', '_q_sourceLoaded', '_q_updateSize'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QQuickLoaderPrivate that Python can read are
  attributes, 11 in all: 'source', 'item', 'object', 'itemContext',
  'incubator', 'initialPropertyValues', 'qmlCallingContext', 'updatingSize',
  'active', 'loadingFromSource', 'asynchronous'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickLoader *QQuickLoaderPrivate::q_func() const': takes in
    Python what 'QQuickLoader *QQuickLoaderPrivate::q_func()' takes.
  - Qt's 'QQuickLoaderPrivate::~QQuickLoaderPrivate()': the destructor:
    Python never removes a C++ QQuickLoaderPrivate.
  - Qt's 'reads the data member char QQuickLoaderPrivate::status': gives a
    single letter as C has it.

  What has no ritual
  ------------------

  2 of the 20 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'non-virtual thunk to QQuickLoaderPrivate.

  What to expect
  --------------

  - The C++ QQuickLoaderPrivate is created at the first use, not by
    'QQuickLoaderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickLoaderPrivate.
  - Each name of Qt's QQuickLoaderPrivate that has no cute function yet,
    '__init__', 'initResize', holds a function that raises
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
  __qt_class__ = 'QQuickLoaderPrivate'

  #  A C++ QQuickLoaderPrivate Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickLoaderPrivate'

  #  The functions Qt calls itself that QQuickLoaderPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'itemGeometryChanged': (
          ('_ZN19QQuickLoaderPrivate19itemGeometryChangedEP10QQuickItem20QQ'
           'uickGeometryChangeRK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtQuick:QQuickGeometryChange'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'itemImplicitWidthChanged': (
          ('_ZN19QQuickLoaderPrivate24itemImplicitWidthChangedEP10QQuickIte'
           'm',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'itemImplicitHeightChanged': (
          ('_ZN19QQuickLoaderPrivate25itemImplicitHeightChangedEP10QQuickIt'
           'em',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickLoaderPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  source = Field()
  item = Field()
  object = Field()
  itemContext = Field()
  incubator = Field()
  initialPropertyValues = Field()
  qmlCallingContext = Field()
  updatingSize = Field()
  active = Field()
  loadingFromSource = Field()
  asynchronous = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.GET
  def _getSource(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickLoaderPrivate::source' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickLoaderPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QQuickLoaderPrivate::source
    address = self.uglySide.call('ritual_get_19QQuickLoaderPrivate6source')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @item.GET
  def _getItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickLoaderPrivate::item'.
    """
    #  reads the data member QQuickItem * QQuickLoaderPrivate::item
    address = self.uglySide.call('ritual_get_19QQuickLoaderPrivate4item')
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @object.GET
  def _getObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QQuickLoaderPrivate::object'.
    """
    #  reads the data member QObject * QQuickLoaderPrivate::object
    address = self.uglySide.call('ritual_get_19QQuickLoaderPrivate6object')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @itemContext.GET
  def _getItemContext(self) -> Optional[QQmlContext]:
    """
    Reads Qt's data member 'QQmlContext * QQuickLoaderPrivate::itemContext'.
    """
    #  reads the data member QQmlContext * QQuickLoaderPrivate::itemContext
    address = self.uglySide.call(
        'ritual_get_19QQuickLoaderPrivate11itemContext',
    )
    from ..QtQml import QQmlContext
    return QQmlContext._cuteAt(address)

  @incubator.GET
  def _getIncubator(self) -> Optional[QQuickLoaderIncubator]:
    """
    Reads Qt's data member 'QQuickLoaderIncubator *
    QQuickLoaderPrivate::incubator'.
    """
    #  reads the data member QQuickLoaderIncubator *
    #      QQuickLoaderPrivate::incubator
    address = self.uglySide.call(
        'ritual_get_19QQuickLoaderPrivate9incubator',
    )
    from . import QQuickLoaderIncubator
    return QQuickLoaderIncubator._cuteAt(address)

  @initialPropertyValues.GET
  def _getInitialPropertyValues(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    QQuickLoaderPrivate::initialPropertyValues' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickLoaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::PersistentValue
    #      QQuickLoaderPrivate::initialPropertyValues
    address = self.uglySide.call(
        'ritual_get_19QQuickLoaderPrivate21initialPropertyValues',
    )
    return QV4.PersistentValue._cuteInside(address, self)

  @qmlCallingContext.GET
  def _getQmlCallingContext(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    QQuickLoaderPrivate::qmlCallingContext' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickLoaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::PersistentValue
    #      QQuickLoaderPrivate::qmlCallingContext
    address = self.uglySide.call(
        'ritual_get_19QQuickLoaderPrivate17qmlCallingContext',
    )
    return QV4.PersistentValue._cuteInside(address, self)

  @updatingSize.GET
  def _getUpdatingSize(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLoaderPrivate::updatingSize'.
    """
    #  reads the data member bool QQuickLoaderPrivate::updatingSize
    return self.uglySide.call(
        'ritual_get_19QQuickLoaderPrivate12updatingSize',
    )

  @active.GET
  def _getActive(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLoaderPrivate::active'.
    """
    #  reads the data member bool QQuickLoaderPrivate::active
    return self.uglySide.call('ritual_get_19QQuickLoaderPrivate6active')

  @loadingFromSource.GET
  def _getLoadingFromSource(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLoaderPrivate::loadingFromSource'.
    """
    #  reads the data member bool QQuickLoaderPrivate::loadingFromSource
    return self.uglySide.call(
        'ritual_get_19QQuickLoaderPrivate17loadingFromSource',
    )

  @asynchronous.GET
  def _getAsynchronous(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLoaderPrivate::asynchronous'.
    """
    #  reads the data member bool QQuickLoaderPrivate::asynchronous
    return self.uglySide.call(
        'ritual_get_19QQuickLoaderPrivate12asynchronous',
    )

  def computeStatus(self) -> QQuickLoader.Status:
    """
    Calls Qt's 'QQuickLoader::Status QQuickLoaderPrivate::computeStatus()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickloaderprivate.html#computeStatus

    Returns
    -------

    QQuickLoader.Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuickLoader.Status(number)' gives.
    """
    #  QQuickLoader::Status QQuickLoaderPrivate::computeStatus() const
    return QQuickLoader.Status(self.uglySide.call(
        'ritual_ZNK19QQuickLoaderPrivate13computeStatusEv',
    ))

  def getImplicitWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickLoaderPrivate::getImplicitWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickloaderprivate.html#getImplicitWidth
    """
    #  qreal QQuickLoaderPrivate::getImplicitWidth() const
    ritual = 'ritual_ZNK19QQuickLoaderPrivate16getImplicitWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QQuickLoaderPrivate16getImplicitWidthEv'
    return self.uglySide.call(ritual)

  def getImplicitHeight(self) -> float:
    """
    Calls Qt's 'qreal QQuickLoaderPrivate::getImplicitHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickloaderprivate.html#getImplicitHeight
    """
    #  qreal QQuickLoaderPrivate::getImplicitHeight() const
    ritual = 'ritual_ZNK19QQuickLoaderPrivate17getImplicitHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QQuickLoaderPrivate17getImplicitHeightEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.SET
  def _setSource(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickLoaderPrivate::source'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('source', value, QUrl)
    #  writes the data member QUrl QQuickLoaderPrivate::source
    self.uglySide.call(
        'ritual_set_19QQuickLoaderPrivate6source', self._valueOf(value),
    )

  @item.SET
  def _setItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickLoaderPrivate::item'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('item', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickLoaderPrivate::item
    self.uglySide.call(
        'ritual_set_19QQuickLoaderPrivate4item', self._addressOf(value),
    )

  @object.SET
  def _setObject(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QQuickLoaderPrivate::object'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('object', value, QObject, NoneType)
    #  writes the data member QObject * QQuickLoaderPrivate::object
    self.uglySide.call(
        'ritual_set_19QQuickLoaderPrivate6object',
        self._addressOf(value, 'QObject'),
    )

  @itemContext.SET
  def _setItemContext(self, value: QQmlContext) -> None:
    """
    Writes Qt's data member 'QQmlContext * QQuickLoaderPrivate::itemContext'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlContext
    if not isinstance(value, (QQmlContext, NoneType)):
      raise TypeException('itemContext', value, QQmlContext, NoneType)
    #  writes the data member QQmlContext * QQuickLoaderPrivate::itemContext
    self.uglySide.call(
        'ritual_set_19QQuickLoaderPrivate11itemContext',
        self._addressOf(value),
    )

  @incubator.SET
  def _setIncubator(self, value: QQuickLoaderIncubator) -> None:
    """
    Writes Qt's data member 'QQuickLoaderIncubator *
    QQuickLoaderPrivate::incubator'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickLoaderIncubator
    if not isinstance(value, (QQuickLoaderIncubator, NoneType)):
      raise TypeException(
          'incubator', value, QQuickLoaderIncubator, NoneType)
    #  writes the data member QQuickLoaderIncubator *
    #      QQuickLoaderPrivate::incubator
    self.uglySide.call(
        'ritual_set_19QQuickLoaderPrivate9incubator', self._addressOf(value),
    )

  @initialPropertyValues.SET
  def _setInitialPropertyValues(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    QQuickLoaderPrivate::initialPropertyValues'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException(
          'initialPropertyValues', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      QQuickLoaderPrivate::initialPropertyValues
    self.uglySide.call(
        'ritual_set_19QQuickLoaderPrivate21initialPropertyValues',
        self._valueOf(value),
    )

  @qmlCallingContext.SET
  def _setQmlCallingContext(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    QQuickLoaderPrivate::qmlCallingContext'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException('qmlCallingContext', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      QQuickLoaderPrivate::qmlCallingContext
    self.uglySide.call(
        'ritual_set_19QQuickLoaderPrivate17qmlCallingContext',
        self._valueOf(value),
    )

  @updatingSize.SET
  def _setUpdatingSize(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLoaderPrivate::updatingSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updatingSize', value, bool)
    #  writes the data member bool QQuickLoaderPrivate::updatingSize
    self.uglySide.call(
        'ritual_set_19QQuickLoaderPrivate12updatingSize', value,
    )

  @active.SET
  def _setActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLoaderPrivate::active'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('active', value, bool)
    #  writes the data member bool QQuickLoaderPrivate::active
    self.uglySide.call('ritual_set_19QQuickLoaderPrivate6active', value)

  @loadingFromSource.SET
  def _setLoadingFromSource(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLoaderPrivate::loadingFromSource'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('loadingFromSource', value, bool)
    #  writes the data member bool QQuickLoaderPrivate::loadingFromSource
    self.uglySide.call(
        'ritual_set_19QQuickLoaderPrivate17loadingFromSource', value,
    )

  @asynchronous.SET
  def _setAsynchronous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLoaderPrivate::asynchronous'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('asynchronous', value, bool)
    #  writes the data member bool QQuickLoaderPrivate::asynchronous
    self.uglySide.call(
        'ritual_set_19QQuickLoaderPrivate12asynchronous', value,
    )

  @overload(QObject)
  @overload(NoneType)
  def setInitialState(self, o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuickLoaderPrivate::setInitialState(QObject *o)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickloaderprivate.html#setInitialState

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickLoaderPrivate::setInitialState(QObject *o)
    self.uglySide.call(
        'ritual_ZN19QQuickLoaderPrivate15setInitialStateEP7QObject',
        self._addressOf(o, 'QObject'),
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
    Qt's 'QQuickLoaderPrivate::QQuickLoaderPrivate()': leans on 'non-virtual
    thunk to QQuickLoaderPrivate::itemGeometryChanged(QQuickItem*,
    QQuickGeometryChange, QRectF const&)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLoaderPrivate.__init__' has no cute function yet. Qt's "
        "'QQuickLoaderPrivate::QQuickLoaderPrivate()': leans on "
        "'non-virtual thunk to "
        "QQuickLoaderPrivate::itemGeometryChanged(QQuickItem*, "
        "QQuickGeometryChange, QRectF const&)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  def q_func(self) -> Optional[QQuickLoader]:
    """
    Calls Qt's 'QQuickLoader *QQuickLoaderPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickloaderprivate.html#q_func

    Returns
    -------

    Optional[QQuickLoader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickLoader *QQuickLoaderPrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QQuickLoaderPrivate6q_funcEv')
    return QQuickLoader._cuteAt(address)

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      item: Optional[QQuickItem],
      change: QQuickGeometryChange,
      oldGeometry: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QQuickLoaderPrivate::itemGeometryChanged(QQuickItem
    *item, QQuickGeometryChange change, const QRectF &oldGeometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickloaderprivate.html#itemGeometryChanged

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    oldGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickLoaderPrivate::itemGeometryChanged(QQuickItem *item,
    #      QQuickGeometryChange change, const QRectF &oldGeometry)
    ritual = (
        'ritual_ZN19QQuickLoaderPrivate19itemGeometryChangedEP10QQuickItem2'
        '0QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickLoaderPrivate19itemGeometryChangedEP10QQuic'
          'kItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(change),
        self._valueOf(oldGeometry),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitWidthChanged(self, a0: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickLoaderPrivate::itemImplicitWidthChanged(QQuickItem
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickloaderprivate.html#itemImplicitWidthChanged

    Parameters
    ----------

    a0 : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickLoaderPrivate::itemImplicitWidthChanged(QQuickItem *a0)
    ritual = (
        'ritual_ZN19QQuickLoaderPrivate24itemImplicitWidthChangedEP10QQuick'
        'Item')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickLoaderPrivate24itemImplicitWidthChangedEP10'
          'QQuickItem')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitHeightChanged(self, a0: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickLoaderPrivate::itemImplicitHeightChanged(QQuickItem *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickloaderprivate.html#itemImplicitHeightChanged

    Parameters
    ----------

    a0 : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickLoaderPrivate::itemImplicitHeightChanged(QQuickItem *a0)
    ritual = (
        'ritual_ZN19QQuickLoaderPrivate25itemImplicitHeightChangedEP10QQuic'
        'kItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickLoaderPrivate25itemImplicitHeightChangedEP1'
          '0QQuickItem')
    self.uglySide.call(ritual, self._addressOf(a0))

  def clear(self) -> None:
    """
    Calls Qt's 'void QQuickLoaderPrivate::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickloaderprivate.html#clear
    """
    #  void QQuickLoaderPrivate::clear()
    self.uglySide.call('ritual_ZN19QQuickLoaderPrivate5clearEv')

  def load(self) -> None:
    """
    Calls Qt's 'void QQuickLoaderPrivate::load()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickloaderprivate.html#load
    """
    #  void QQuickLoaderPrivate::load()
    self.uglySide.call('ritual_ZN19QQuickLoaderPrivate4loadEv')

  @overload(QQmlIncubator.Status)
  def incubatorStateChanged(self, status: QQmlIncubator.Status) -> None:
    """
    Calls Qt's 'void
    QQuickLoaderPrivate::incubatorStateChanged(QQmlIncubator::Status
    status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickloaderprivate.html#incubatorStateChanged

    Parameters
    ----------

    status : QQmlIncubator.Status
      Passed on as its number.
    """
    #  void QQuickLoaderPrivate::incubatorStateChanged(QQmlIncubator::Status
    #      status)
    self.uglySide.call(
        'ritual_ZN19QQuickLoaderPrivate21incubatorStateChangedEN13QQmlIncub'
        'ator6StatusE',
        status.value,
    )

  def disposeInitialPropertyValues(self) -> None:
    """
    Calls Qt's 'void QQuickLoaderPrivate::disposeInitialPropertyValues()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickloaderprivate.html
    """
    #  void QQuickLoaderPrivate::disposeInitialPropertyValues()
    self.uglySide.call(
        'ritual_ZN19QQuickLoaderPrivate28disposeInitialPropertyValuesEv',
    )

  def updateStatus(self) -> None:
    """
    Calls Qt's 'void QQuickLoaderPrivate::updateStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickloaderprivate.html#updateStatus
    """
    #  void QQuickLoaderPrivate::updateStatus()
    self.uglySide.call('ritual_ZN19QQuickLoaderPrivate12updateStatusEv')

  def createComponent(self) -> None:
    """
    Calls Qt's 'void QQuickLoaderPrivate::createComponent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickloaderprivate.html#createComponent
    """
    #  void QQuickLoaderPrivate::createComponent()
    self.uglySide.call('ritual_ZN19QQuickLoaderPrivate15createComponentEv')

  def _q_sourceLoaded(self) -> None:
    """
    Calls Qt's 'void QQuickLoaderPrivate::_q_sourceLoaded()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickloaderprivate.html#_q_sourceLoaded
    """
    #  void QQuickLoaderPrivate::_q_sourceLoaded()
    self.uglySide.call('ritual_ZN19QQuickLoaderPrivate15_q_sourceLoadedEv')

  @overload()
  @overload(bool)
  def _q_updateSize(self, loaderGeometryChanged: bool = True) -> None:
    """
    Calls Qt's 'void QQuickLoaderPrivate::_q_updateSize(bool
    loaderGeometryChanged)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickloaderprivate.html#_q_updateSize

    Parameters
    ----------

    loaderGeometryChanged : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQuickLoaderPrivate::_q_updateSize(bool loaderGeometryChanged)
    self.uglySide.call(
        'ritual_ZN19QQuickLoaderPrivate13_q_updateSizeEb',
        loaderGeometryChanged,
    )

  @staticmethod
  def initResize(*__, **_) -> Never:
    """
    Qt's 'void QQuickLoaderPrivate::initResize()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'watchedChanges'.
    """
    raise NotImplementedError(
        "'QQuickLoaderPrivate.initResize' has no cute function yet. Qt's "
        "'void QQuickLoaderPrivate::initResize()': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'watchedChanges'.")
