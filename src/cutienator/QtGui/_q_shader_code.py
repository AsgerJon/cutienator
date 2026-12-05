"""
QShaderCode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qshader.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QShaderCode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QShaderCode: a plain Python object standing in front
  of one C++ QShaderCode.

  C++ hands a QShaderCode around as a copy, so every C++ QShaderCode behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QShaderCode that has a ritual and that Python can
  call so far, 4 names in all: 'shader', 'setShader', 'entryPoint',
  'setEntryPoint'. It can be made from Python, in 3 ways; see '__init__'. The
  data members of Qt's QShaderCode that Python can read are attributes, 2 in
  all: 'm_shader', 'm_entryPoint'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QShaderCode::~QShaderCode()': the destructor: Python removes its
    C++ QShaderCode by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QShaderCode is created at the first use, not by
    'QShaderCode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QShaderCode back gives a copy the ritual made for
    Python, in a new cute QShaderCode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShaderCode'

  #  What C++ makes a QShaderCode of, unasked, where a QShaderCode is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QShaderCode is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QByteArray',)

  #  Qt's '~QShaderCode()'. Naming it makes this a value class: Python owns
  #  every C++ QShaderCode behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QShaderCodeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QShaderCode, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_shader = Field()
  m_entryPoint = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shader.GET
  def _getM_shader(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QShaderCode::m_shader' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QShaderCode. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QShaderCode::m_shader
    address = self.uglySide.call('ritual_get_11QShaderCode8m_shader')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_entryPoint.GET
  def _getM_entryPoint(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QShaderCode::m_entryPoint' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QShaderCode. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QShaderCode::m_entryPoint
    address = self.uglySide.call('ritual_get_11QShaderCode12m_entryPoint')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  def shader(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QShaderCode::shader() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshadercode.html#shader

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QShaderCode::shader() const
    address = self.uglySide.call('ritual_ZNK11QShaderCode6shaderEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def entryPoint(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QShaderCode::entryPoint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshadercode.html#entryPoint

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QShaderCode::entryPoint() const
    address = self.uglySide.call('ritual_ZNK11QShaderCode10entryPointEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shader.SET
  def _setM_shader(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QShaderCode::m_shader'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_shader', value, QByteArray)
    #  writes the data member QByteArray QShaderCode::m_shader
    self.uglySide.call(
        'ritual_set_11QShaderCode8m_shader', self._valueOf(value),
    )

  @m_entryPoint.SET
  def _setM_entryPoint(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QShaderCode::m_entryPoint'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_entryPoint', value, QByteArray)
    #  writes the data member QByteArray QShaderCode::m_entryPoint
    self.uglySide.call(
        'ritual_set_11QShaderCode12m_entryPoint', self._valueOf(value),
    )

  @overload(QByteArray)
  def setShader(self, code: QByteArray) -> None:
    """
    Calls Qt's 'void QShaderCode::setShader(const QByteArray &code)'.

    Qt's own words: https://doc.qt.io/qt-6/qshadercode.html#setShader

    Parameters
    ----------

    code : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QShaderCode::setShader(const QByteArray &code)
    self.uglySide.call(
        'ritual_ZN11QShaderCode9setShaderERK10QByteArray',
        self._valueOf(code),
    )

  @overload(QByteArray)
  def setEntryPoint(self, entry: QByteArray) -> None:
    """
    Calls Qt's 'void QShaderCode::setEntryPoint(const QByteArray &entry)'.

    Qt's own words: https://doc.qt.io/qt-6/qshadercode.html#setEntryPoint

    Parameters
    ----------

    entry : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QShaderCode::setEntryPoint(const QByteArray &entry)
    self.uglySide.call(
        'ritual_ZN11QShaderCode13setEntryPointERK10QByteArray',
        self._valueOf(entry),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShaderCode:
    """
    Gives a new QShaderCode made by Qt's copy constructor: a C++ QShaderCode
    of its own, which Python owns, holding what this one holds.
    """
    return QShaderCode(self)

  def __deepcopy__(self, memo: dict) -> QShaderCode:
    """As '__copy__': C++ copies a QShaderCode whole."""
    return QShaderCode(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QShaderCode::QShaderCode()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qshadercode.html#QShaderCode
    """
    #  QShaderCode::QShaderCode()
    self._noteCreation(QShaderCode, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QShaderCodeC1Ev',
    ))

  @overload(QByteArray)
  @overload(QByteArray, QByteArray)
  def __init__(
      self,
      code: QByteArray,
      entry: Optional[QByteArray] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QShaderCode::QShaderCode(const QByteArray
    &code, const QByteArray &entry)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qshadercode.html#QShaderCode

    Parameters
    ----------

    code : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    entry : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.
    """
    #  QShaderCode::QShaderCode(const QByteArray &code, const QByteArray
    #      &entry)
    if entry is None:
      from ..QtCore import QByteArray
      entry = QByteArray()
    self._noteCreation(QShaderCode, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QShaderCodeC1ERK10QByteArrayS2_',
        self._valueOf(code), self._valueOf(entry),
    ))

  @overload(THIS)
  def __init__(self, other: QShaderCode) -> None:
    """
    Notes what was given, for Qt's 'QShaderCode::QShaderCode(const
    QShaderCode &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qshadercode.html#QShaderCode

    Parameters
    ----------

    other : QShaderCode
      Passed on as a value: Qt reads the C++ QShaderCode, which stays
      Python's own.
    """
    #  QShaderCode::QShaderCode(const QShaderCode &other)
    self._noteCreation(QShaderCode, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QShaderCodeC1ERKS_', self._valueOf(other),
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


#  Qt's 'QMap<QShaderKey, QShaderCode>', which 'QMap[QShaderKey,
#  QShaderCode]' gives. It is completed here, in the file of the class whose
#  rituals it has.
from . import QShaderKey
QMap.createSpecialization(
    QShaderKey, QShaderCode, 'value',
    keyCrossing='value',
    make='ritual_map_make_QMap_QShaderKey_QShaderCode',
    put='ritual_map_put_QMap_QShaderKey_QShaderCode',
    size='ritual_map_size_QMap_QShaderKey_QShaderCode',
    key='ritual_map_key_QMap_QShaderKey_QShaderCode',
    value='ritual_map_value_QMap_QShaderKey_QShaderCode',
    has='ritual_map_has_QMap_QShaderKey_QShaderCode',
    get='ritual_map_get_QMap_QShaderKey_QShaderCode',
    drop='ritual_map_drop_QMap_QShaderKey_QShaderCode',
)
