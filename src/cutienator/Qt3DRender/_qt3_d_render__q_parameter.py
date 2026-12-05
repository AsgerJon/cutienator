"""
Qt3DRender::QParameter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/qparameter.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QParameter(Qt3DCore.QNode):
  """
  The cute side of Qt's Qt3DRender::QParameter: a plain Python object
  standing in front of one C++ Qt3DRender::QParameter.

  It is built on the cute 'Qt3DCore::QNode', as Qt's Qt3DRender::QParameter
  is built on Qt's Qt3DCore::QNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QParameter that has a ritual and that
  Python can call so far, 9 names in all: 'metaObject', 'tr', 'name',
  'value', 'setName', 'setValue', 'valueChanged', 'nameChanged', 'd_func'. It
  can be made from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DRender::QParameter::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int Qt3DRender::QParameter::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DRender::QParameter::~QParameter()': the destructor: Python
    never removes a C++ Qt3DRender::QParameter.
  - Qt's 'const QParameterPrivate *Qt3DRender::QParameter::d_func() const':
    takes in Python what 'QParameterPrivate
    *Qt3DRender::QParameter::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 19 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DRender::QParameter is created at the first use, not by
    'Qt3DRender::QParameter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QParameter.
  - Qt tells when it has removed the C++ Qt3DRender::QParameter. Every call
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
    Calls Qt's 'QString Qt3DRender::QParameter::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qparameter.html#tr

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
    #  QString Qt3DRender::QParameter::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender10QParameter2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QParameter'
  #  The signals Qt declares in Qt3DRender::QParameter, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('valueChanged', 'nameChanged')

  #  What C++ makes a Qt3DRender::QParameter of, unasked, where a
  #  Qt3DRender::QParameter is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  Qt3DRender::QParameter is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Qt3DRender.QParameterPrivate',)

  #  A C++ Qt3DRender::QParameter Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QParameter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DRender::QParameter::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qparameter.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DRender::QParameter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender10QParameter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def name(self) -> str:
    """
    Calls Qt's 'QString Qt3DRender::QParameter::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qparameter.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DRender::QParameter::name() const
    return self.uglySide.call('ritual_ZNK10Qt3DRender10QParameter4nameEv')

  def value(self) -> QVariant:
    """
    Calls Qt's 'QVariant Qt3DRender::QParameter::value() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qparameter.html#value

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant Qt3DRender::QParameter::value() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender10QParameter5valueEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void Qt3DRender::QParameter::setName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qparameter.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DRender::QParameter::setName(const QString &name)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender10QParameter7setNameERK7QString', name,
    )

  @overload(QVariant)
  def setValue(self, dv: QVariant) -> None:
    """
    Calls Qt's 'void Qt3DRender::QParameter::setValue(const QVariant &dv)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qparameter.html#setValue

    Parameters
    ----------

    dv : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DRender::QParameter::setValue(const QVariant &dv)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender10QParameter8setValueERK8QVariant',
        self._valueOf(dv),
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
  @overload(Qt3DCore.QNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[Qt3DCore.QNode] = None) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QParameter::QParameter(Qt3DCore::QNode *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qparameter.html#QParameter

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DRender::QParameter::QParameter(Qt3DCore::QNode *parent)
    self._noteCreation(QParameter, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender10QParameterC1EPN8Qt3DCore5QNodeE',
        self._addressOf(parent),
    ))

  @overload(str, QVariant)
  @overload(str, QVariant, Qt3DCore.QNode)
  @overload(str, QVariant, NoneType)
  def __init__(
      self,
      name: str,
      value: QVariant,
      parent: Optional[Qt3DCore.QNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'Qt3DRender::QParameter::QParameter(const
    QString &name, const QVariant &value, Qt3DCore::QNode *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qparameter.html#QParameter

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DRender::QParameter::QParameter(const QString &name, const QVariant
    #      &value, Qt3DCore::QNode *parent)
    self._noteCreation(QParameter, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender10QParameterC1ERK7QStringRK8QVariantPN8Qt3DCo'
        're5QNodeE',
        name, self._valueOf(value), self._addressOf(parent),
    ))

  @overload(str, WAIT['Qt3DRender.QAbstractTexture'])
  @overload(str, NoneType)
  @overload(str, WAIT['Qt3DRender.QAbstractTexture'], Qt3DCore.QNode)
  @overload(str, WAIT['Qt3DRender.QAbstractTexture'], NoneType)
  @overload(str, NoneType, Qt3DCore.QNode)
  @overload(str, NoneType, NoneType)
  def __init__(
      self,
      name: str,
      texture: Optional[Qt3DRender.QAbstractTexture],
      parent: Optional[Qt3DCore.QNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'Qt3DRender::QParameter::QParameter(const
    QString &name, QAbstractTexture *texture, Qt3DCore::QNode *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qparameter.html#QParameter

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    texture : Optional[Qt3DRender.QAbstractTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DRender::QParameter::QParameter(const QString &name,
    #      QAbstractTexture *texture, Qt3DCore::QNode *parent)
    self._noteCreation(QParameter, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender10QParameterC1ERK7QStringPNS_16QAbstractTextu'
        'reEPN8Qt3DCore5QNodeE',
        name, self._addressOf(texture), self._addressOf(parent),
    ))

  @overload(WAIT['Qt3DRender.QParameterPrivate'])
  @overload(WAIT['Qt3DRender.QParameterPrivate'], Qt3DCore.QNode)
  @overload(WAIT['Qt3DRender.QParameterPrivate'], NoneType)
  def __init__(
      self,
      dd: Qt3DRender.QParameterPrivate,
      parent: Optional[Qt3DCore.QNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QParameter::QParameter(QParameterPrivate &dd,
    Qt3DCore::QNode *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qparameter.html#QParameter

    Parameters
    ----------

    dd : Qt3DRender.QParameterPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DRender::QParameter::QParameter(QParameterPrivate &dd,
    #      Qt3DCore::QNode *parent)
    self._noteCreation(QParameter, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender10QParameterC1ERNS_17QParameterPrivateEPN8Qt3'
        'DCore5QNodeE',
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

  @overload(QVariant)
  def valueChanged(self, value: QVariant) -> None:
    """
    Calls Qt's 'void Qt3DRender::QParameter::valueChanged(const QVariant
    &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qparameter.html#valueChanged

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DRender::QParameter::valueChanged(const QVariant &value)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender10QParameter12valueChangedERK8QVariant',
        self._valueOf(value),
    )

  @overload(str)
  def nameChanged(self, name: str) -> None:
    """
    Calls Qt's 'void Qt3DRender::QParameter::nameChanged(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qparameter.html#nameChanged

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DRender::QParameter::nameChanged(const QString &name)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender10QParameter11nameChangedERK7QString', name,
    )

  def d_func(self) -> Optional[Qt3DRender.QParameterPrivate]:
    """
    Calls Qt's 'QParameterPrivate *Qt3DRender::QParameter::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qparameter.html#d_func

    Returns
    -------

    Optional[Qt3DRender.QParameterPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QParameterPrivate *Qt3DRender::QParameter::d_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender10QParameter6d_funcEv',
    )
    return Qt3DRender.QParameterPrivate._cuteAt(address)


#  Qt's 'QList<Qt3DRender::QParameter *>': the list of
#  Qt3DRender::QParameter, which 'QList[QParameter]' gives. It is made here,
#  so that there is one as soon as there can be a Qt3DRender::QParameter.
QList.createSpecialization(
    QParameter, 'address',
    make='ritual_list_make_Qt3DRender__QParameter_ptr',
    add='ritual_list_add_Qt3DRender__QParameter_ptr',
    size='ritual_list_size_Qt3DRender__QParameter_ptr',
    at='ritual_list_at_Qt3DRender__QParameter_ptr',
    drop='ritual_list_drop_Qt3DRender__QParameter_ptr',
)
