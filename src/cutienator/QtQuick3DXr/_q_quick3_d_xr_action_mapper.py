"""
QQuick3DXrActionMapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DXr/6.12.0/QtQuick3DXr/private/qquick3dxractionmapper_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DXrActionMapper to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QMultiHash, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


class QQuick3DXrActionMapper(QObject):
  """
  The cute side of Qt's QQuick3DXrActionMapper: a plain Python object
  standing in front of one C++ QQuick3DXrActionMapper.

  It is built on the cute 'QObject', as Qt's QQuick3DXrActionMapper is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DXrActionMapper that has a ritual and that
  Python can call so far, 1 name in all: 'metaObject'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QQuick3DXrActionMapper that Python can read are
  attributes, 2 in all: 'm_actions', 'm_customActions'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DXrActionMapper::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DXrActionMapper::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  11 of the 14 functions Qt declares: 8 leans on 'vtable for
  QQuick3DXrActionMapper', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken; 2 not a gap; 1 leans on
  'QQuick3DXrActionMapper.

  What to expect
  --------------

  - The C++ QQuick3DXrActionMapper is created at the first use, not by
    'QQuick3DXrActionMapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DXrActionMapper.
  - Qt tells when it has removed the C++ QQuick3DXrActionMapper. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DXrActionMapper that has no cute function yet,
    '__init__', 'getHapticEffects', 'handleInput', 'instance',
    'registerAction', 'registerHapticEffect', 'removeAction',
    'removeHapticEffect', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QQuick3DXrActionMapper, each a class in
  #  here as in C++.

  class HapticData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DXrActionMapper::HapticData: a plain Python
    object standing in front of one C++ QQuick3DXrActionMapper::HapticData.

    C++ hands a QQuick3DXrActionMapper::HapticData around as a copy, so every
    C++ QQuick3DXrActionMapper::HapticData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuick3DXrActionMapper::HapticData yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DXrActionMapper::HapticData::~HapticData()': the
      destructor: Python removes its C++ QQuick3DXrActionMapper::HapticData
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQuick3DXrActionMapper::HapticData is created at the first use,
      not by 'QQuick3DXrActionMapper::HapticData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DXrActionMapper::HapticData back gives a
      copy the ritual made for Python, in a new cute
      QQuick3DXrActionMapper::HapticData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DXrActionMapper::HapticData'

    #  Qt's '~QQuick3DXrActionMapper::HapticData()'. Naming it makes this a
    #  value class: Python owns every C++ QQuick3DXrActionMapper::HapticData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN22QQuick3DXrActionMapper10HapticDataD1Ev'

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

    def __copy__(self) -> HapticData:
      """
      Gives a new QQuick3DXrActionMapper::HapticData made by Qt's copy
      constructor: a C++ QQuick3DXrActionMapper::HapticData of its own, which
      Python owns, holding what this one holds.
      """
      return QQuick3DXrActionMapper.HapticData(self)

    def __deepcopy__(self, memo: dict) -> HapticData:
      """As '__copy__': C++ copies a QQuick3DXrActionMapper::HapticData whole."""
      return QQuick3DXrActionMapper.HapticData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DXrActionMapper::HapticData::HapticData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dxractionmapper-hapticdata.html
      """
      #  QQuick3DXrActionMapper::HapticData::HapticData()
      self._noteCreation(
          QQuick3DXrActionMapper.HapticData, lambda: Rituals.callFrom(
              'QtQuick3DXr',
              'ritual_ZN22QQuick3DXrActionMapper10HapticDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuick3DXrActionMapper.HapticData) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DXrActionMapper::HapticData::HapticData(const
      QQuick3DXrActionMapper::HapticData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dxractionmapper-hapticdata.html

      Parameters
      ----------

      other : QQuick3DXrActionMapper.HapticData
        Passed on as a value: Qt reads the C++
        QQuick3DXrActionMapper::HapticData, which stays Python's own.
      """
      #  QQuick3DXrActionMapper::HapticData::HapticData(const
      #      QQuick3DXrActionMapper::HapticData &other)
      self._noteCreation(
          QQuick3DXrActionMapper.HapticData, lambda: Rituals.callFrom(
              'QtQuick3DXr',
              'ritual_ZN22QQuick3DXrActionMapper10HapticDataC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DXrActionMapper'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DXrActionMapper, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_actions = Field()
  m_customActions = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_actions.GET
  def _getM_actions(self) -> QMultiHash['quint32', QQuick3DXrInputAction]:
    """
    Reads Qt's data member 'QMultiHash<quint32, QQuick3DXrInputAction *>
    QQuick3DXrActionMapper::m_actions' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuick3DXrActionMapper. It keeps this object alive while it is held.
    """
    #  reads the data member QMultiHash<quint32, QQuick3DXrInputAction *>
    #      QQuick3DXrActionMapper::m_actions
    address = self.uglySide.call(
        'ritual_get_22QQuick3DXrActionMapper9m_actions',
    )
    from . import QQuick3DXrInputAction
    return QMultiHash['quint32', QQuick3DXrInputAction]._cuteInside(address, self)

  @m_customActions.GET
  def _getM_customActions(self) -> QMultiHash[str, QQuick3DXrInputAction]:
    """
    Reads Qt's data member 'QMultiHash<QString, QQuick3DXrInputAction *>
    QQuick3DXrActionMapper::m_customActions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DXrActionMapper. It keeps this object alive while it is held.
    """
    #  reads the data member QMultiHash<QString, QQuick3DXrInputAction *>
    #      QQuick3DXrActionMapper::m_customActions
    address = self.uglySide.call(
        'ritual_get_22QQuick3DXrActionMapper15m_customActions',
    )
    from . import QQuick3DXrInputAction
    return QMultiHash[str, QQuick3DXrInputAction]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DXrActionMapper::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxractionmapper.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DXrActionMapper::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuick3DXrActionMapper10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_actions.SET
  def _setM_actions(
      self,
      value: QMultiHash['quint32', QQuick3DXrInputAction],
  ) -> None:
    """
    Writes Qt's data member 'QMultiHash<quint32, QQuick3DXrInputAction *>
    QQuick3DXrActionMapper::m_actions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DXrInputAction
    if isinstance(value, (list, tuple)):
      value = QMultiHash['quint32', QQuick3DXrInputAction](value)
    if not isinstance(value, QMultiHash['quint32', QQuick3DXrInputAction]):
      raise TypeException(
          'm_actions', value, QMultiHash['quint32', QQuick3DXrInputAction])
    #  writes the data member QMultiHash<quint32, QQuick3DXrInputAction *>
    #      QQuick3DXrActionMapper::m_actions
    self.uglySide.call(
        'ritual_set_22QQuick3DXrActionMapper9m_actions',
        self._valueOf(value),
    )

  @m_customActions.SET
  def _setM_customActions(
      self,
      value: QMultiHash[str, QQuick3DXrInputAction],
  ) -> None:
    """
    Writes Qt's data member 'QMultiHash<QString, QQuick3DXrInputAction *>
    QQuick3DXrActionMapper::m_customActions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DXrInputAction
    if isinstance(value, (list, tuple)):
      value = QMultiHash[str, QQuick3DXrInputAction](value)
    if not isinstance(value, QMultiHash[str, QQuick3DXrInputAction]):
      raise TypeException(
          'm_customActions', value, QMultiHash[str, QQuick3DXrInputAction])
    #  writes the data member QMultiHash<QString, QQuick3DXrInputAction *>
    #      QQuick3DXrActionMapper::m_customActions
    self.uglySide.call(
        'ritual_set_22QQuick3DXrActionMapper15m_customActions',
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
    Qt's 'QQuick3DXrActionMapper::QQuick3DXrActionMapper(QObject *parent)':
    leans on 'vtable for QQuick3DXrActionMapper', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrActionMapper.__init__' has no cute function yet. Qt's "
        "'QQuick3DXrActionMapper::QQuick3DXrActionMapper(QObject *parent)': "
        "leans on 'vtable for QQuick3DXrActionMapper', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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

  @staticmethod
  def getHapticEffects(*__, **_) -> Never:
    """
    Qt's 'QList<QPointer<QQuick3DXrHapticFeedback>>
    QQuick3DXrActionMapper::getHapticEffects(QtQuick3DXr::Controller
    controller)': leans on 'vtable for QQuick3DXrActionMapper', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrActionMapper.getHapticEffects' has no cute function "
        "yet. Qt's 'QList<QPointer<QQuick3DXrHapticFeedback>> "
        "QQuick3DXrActionMapper::getHapticEffects(QtQuick3DXr::Controller "
        "controller)': leans on 'vtable for QQuick3DXrActionMapper', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def handleInput(*__, **_) -> Never:
    """
    Qt's 'void
    QQuick3DXrActionMapper::handleInput(QQuick3DXrInputAction::Action id,
    QtQuick3DXr::Controller controller, const char *shortName, float value)':
    leans on 'vtable for QQuick3DXrActionMapper', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrActionMapper.handleInput' has no cute function yet. "
        "Qt's 'void "
        "QQuick3DXrActionMapper::handleInput(QQuick3DXrInputAction::Action "
        "id, QtQuick3DXr::Controller controller, const char *shortName, "
        "float value)': leans on 'vtable for QQuick3DXrActionMapper', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def instance(*__, **_) -> Never:
    """
    Qt's 'QQuick3DXrActionMapper *QQuick3DXrActionMapper::instance()': leans
    on 'vtable for QQuick3DXrActionMapper', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrActionMapper.instance' has no cute function yet. Qt's "
        "'QQuick3DXrActionMapper *QQuick3DXrActionMapper::instance()': "
        "leans on 'vtable for QQuick3DXrActionMapper', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def registerAction(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrActionMapper::registerAction(QQuick3DXrInputAction
    *action)': leans on 'vtable for QQuick3DXrActionMapper', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrActionMapper.registerAction' has no cute function yet. "
        "Qt's 'void "
        "QQuick3DXrActionMapper::registerAction(QQuick3DXrInputAction "
        "*action)': leans on 'vtable for QQuick3DXrActionMapper', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def registerHapticEffect(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrActionMapper::registerHapticEffect(
    QPointer<QQuick3DXrHapticFeedback> a0)': leans on 'vtable for
    QQuick3DXrActionMapper', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrActionMapper.registerHapticEffect' has no cute function "
        "yet. Qt's 'void "
        "QQuick3DXrActionMapper::registerHapticEffect(QPointer<QQuick3DXrHap"
        "ticFeedback> a0)': leans on 'vtable for QQuick3DXrActionMapper', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def removeAction(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrActionMapper::removeAction(QQuick3DXrInputAction
    *action)': leans on 'vtable for QQuick3DXrActionMapper', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrActionMapper.removeAction' has no cute function yet. "
        "Qt's 'void "
        "QQuick3DXrActionMapper::removeAction(QQuick3DXrInputAction "
        "*action)': leans on 'vtable for QQuick3DXrActionMapper', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def removeHapticEffect(*__, **_) -> Never:
    """
    Qt's 'void
    QQuick3DXrActionMapper::removeHapticEffect(QQuick3DXrHapticFeedback
    *action)': leans on 'vtable for QQuick3DXrActionMapper', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrActionMapper.removeHapticEffect' has no cute function "
        "yet. Qt's 'void "
        "QQuick3DXrActionMapper::removeHapticEffect(QQuick3DXrHapticFeedback"
        " *action)': leans on 'vtable for QQuick3DXrActionMapper', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
