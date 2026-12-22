"""
QShaderCode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QShaderCode in
#  'rhi/qshader.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QByteArray


class QShaderCode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QShaderCode: one form of a shader, as a QShader
  holds it: its text (GLSL, HLSL, the language of Metal) or its bytes
  (SPIR-V), and the name of the function it begins at.
  'QShader.shader(key)' gives one, and 'QShader.setShader(key, code)'
  takes one.

  A program makes one, as in C++: 'QShaderCode(code)', or
  'QShaderCode(code, entry)'; 'QShaderCode()' holds nothing. C++ hands
  one around as a copy, so every C++ object behind a cute one is
  Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'shader', 'setShader', 'entryPoint', 'setEntryPoint', '__eq__' and
  '__ne__'. It can be made from Python, in 4 ways; see '__init__'.

  What to expect
  --------------

  - The code and the name are each a QByteArray, as in Qt:
    'bytes(code.shader())' gives the bytes of Python, and
    'QByteArray(b"...")' takes them.
  - Two are equal where the code and the name are.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.

  What is left out, and why
  -------------------------

  - Qt's 'qHash' of a QShaderCode: no cute class takes Qt's hash.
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

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_shader_code_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def shader(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QShaderCode::shader() const': the text or the
    bytes of this form of the shader.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns
      it.
    """
    #  QByteArray QShaderCode::shader() const
    address = self.uglySide.call('ritual_cute_shader_code_shader')
    return QByteArray._cuteOwning(address)

  def entryPoint(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QShaderCode::entryPoint() const': the name of
    the function the shader begins at, as 'main'.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns
      it.
    """
    #  QByteArray QShaderCode::entryPoint() const
    address = self.uglySide.call('ritual_cute_shader_code_entry_point')
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray)
  def setShader(self, code: QByteArray) -> None:
    """
    Calls Qt's 'void QShaderCode::setShader(const QByteArray &code)'.

    Parameters
    ----------

    code : QByteArray
      Passed on as a value: Qt copies the C++ QByteArray, which stays
      Python's own.
    """
    #  void QShaderCode::setShader(const QByteArray &code)
    self.uglySide.call(
        'ritual_cute_shader_code_set_shader', self._valueOf(code))

  @overload(QByteArray)
  def setEntryPoint(self, entry: QByteArray) -> None:
    """
    Calls Qt's 'void QShaderCode::setEntryPoint(const QByteArray
    &entry)'.

    Parameters
    ----------

    entry : QByteArray
      Passed on as a value: Qt copies the C++ QByteArray, which stays
      Python's own.
    """
    #  void QShaderCode::setEntryPoint(const QByteArray &entry)
    self.uglySide.call(
        'ritual_cute_shader_code_set_entry_point', self._valueOf(entry))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShaderCode:
    """
    Gives a new QShaderCode made by C++'s copy constructor: a C++ object of
    its own, which Python owns, holding what this one holds.
    """
    return QShaderCode(self)

  def __deepcopy__(self, memo: dict) -> QShaderCode:
    """As '__copy__': C++ copies a QShaderCode whole."""
    return QShaderCode(self)

  @overload(THIS)
  def __eq__(self, rhs: QShaderCode) -> bool:
    """
    Calls Qt's 'bool operator==(const QShaderCode &lhs, const QShaderCode
    &rhs)': whether the code and the name of the function it begins at
    are the same.
    """
    #  bool operator==(const QShaderCode &lhs, const QShaderCode &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_code_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QShaderCode) -> bool:
    """
    Calls Qt's 'bool operator!=(const QShaderCode &lhs, const QShaderCode
    &rhs)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QShaderCode &lhs, const QShaderCode &rhs)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_code_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QShaderCode::QShaderCode()', which is
    called at the first use: no code and no name.
    """
    #  QShaderCode::QShaderCode()
    self._noteCreation(QShaderCode, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_code_new',
    ))

  @overload(QByteArray)
  def __init__(self, code: QByteArray) -> None:
    """
    Calls Qt's 'QShaderCode::QShaderCode(const QByteArray &code, const
    QByteArray &entry)' at once, as C++ does, with no name for 'entry',
    as Qt has it where it is left out: Qt reads what it is handed as it
    is now.

    Parameters
    ----------

    code : QByteArray
      Passed on as a value: Qt copies the C++ QByteArray, which stays
      Python's own.
    """
    #  QShaderCode::QShaderCode(const QByteArray &code, const QByteArray
    #      &entry)
    entry = QByteArray()
    self._noteCreation(QShaderCode, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_code_new_of', self._valueOf(code),
        self._valueOf(entry),
    ))
    self._getUglySide()

  @overload(QByteArray, QByteArray)
  def __init__(self, code: QByteArray, entry: QByteArray) -> None:
    """
    Calls Qt's 'QShaderCode::QShaderCode(const QByteArray &code, const
    QByteArray &entry)' at once, as C++ does: Qt reads what it is handed
    as it is now.

    Parameters
    ----------

    code : QByteArray
      Passed on as a value: Qt copies the C++ QByteArray, which stays
      Python's own.

    entry : QByteArray
      Passed on as a value: Qt copies the C++ QByteArray, which stays
      Python's own.
    """
    #  QShaderCode::QShaderCode(const QByteArray &code, const QByteArray
    #      &entry)
    self._noteCreation(QShaderCode, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_code_new_of', self._valueOf(code),
        self._valueOf(entry),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QShaderCode) -> None:
    """
    Calls C++'s copy constructor of QShaderCode at once, as C++ does: it
    reads what it is handed as it is now.

    Parameters
    ----------

    other : QShaderCode
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QShaderCode::QShaderCode(const QShaderCode &other)
    self._noteCreation(QShaderCode, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_code_copy', self._valueOf(other),
    ))
    self._getUglySide()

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
