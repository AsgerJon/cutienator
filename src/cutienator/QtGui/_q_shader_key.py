"""
QShaderKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QShaderKey in 'rhi/qshader.h',
#  a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QShader, QShaderVersion


class QShaderKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QShaderKey: the name of one form of a shader
  among those a QShader holds: the language ('QShader.Source', as
  SPIR-V, GLSL, HLSL), the version of that language (a
  'QShaderVersion'), and the variant ('QShader.Variant').
  'QShader.availableShaders()' gives the keys of a shader, and
  'QShader.shader(key)' the form a key names.

  A program makes one, as in C++: 'QShaderKey(QShader.Source.GlslShader,
  QShaderVersion(440))'; 'QShaderKey()' names SPIR-V of version 100,
  the standard variant. C++ hands one around as a copy, so every C++
  object behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'source', 'setSource', 'sourceVersion', 'setSourceVersion',
  'sourceVariant', 'setSourceVariant', '__eq__', '__ne__' and '__lt__'.
  It can be made from Python, in 4 ways; see '__init__'. 'QList[
  QShaderKey]' is the list of them, which 'QShader.availableShaders'
  gives.

  What to expect
  --------------

  - Two are equal where the language, the version and the variant are;
    one is less than another by the language first, then the version,
    then the variant: Qt's '<', by which a QShader sorts its forms.
    Python's '>' is that turned round; Qt has no '<=' and no '>='.
  - 'sourceVersion' gives a copy: changing it changes nothing in the
    key until it is handed to 'setSourceVersion'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.

  What is left out, and why
  -------------------------

  - Qt's 'qHash' of a QShaderKey: no cute class takes Qt's hash, and a
    QShaderKey is no key of a dict or member of a set.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShaderKey'

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_shader_key_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def source(self) -> QShader.Source:
    """Calls Qt's 'QShader::Source QShaderKey::source() const'."""
    #  QShader::Source QShaderKey::source() const
    return QShader.Source(self.uglySide.call(
        'ritual_cute_shader_key_source',
    ))

  def sourceVersion(self) -> QShaderVersion:
    """
    Calls Qt's 'QShaderVersion QShaderKey::sourceVersion() const'.

    Returns
    -------

    QShaderVersion
      A new cute QShaderVersion around the copy Qt gave back. Python
      owns it; changing it changes nothing in the key.
    """
    #  QShaderVersion QShaderKey::sourceVersion() const
    address = self.uglySide.call('ritual_cute_shader_key_source_version')
    return QShaderVersion._cuteOwning(address)

  def sourceVariant(self) -> QShader.Variant:
    """Calls Qt's 'QShader::Variant QShaderKey::sourceVariant() const'."""
    #  QShader::Variant QShaderKey::sourceVariant() const
    return QShader.Variant(self.uglySide.call(
        'ritual_cute_shader_key_source_variant',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QShader.Source)
  def setSource(self, s: QShader.Source) -> None:
    """Calls Qt's 'void QShaderKey::setSource(QShader::Source s)'."""
    #  void QShaderKey::setSource(QShader::Source s)
    self.uglySide.call(
        'ritual_cute_shader_key_set_source', self._namedNumber('s', s))

  @overload(QShaderVersion)
  def setSourceVersion(self, sver: QShaderVersion) -> None:
    """
    Calls Qt's 'void QShaderKey::setSourceVersion(const QShaderVersion
    &sver)'.

    Parameters
    ----------

    sver : QShaderVersion
      Passed on as a value: the key keeps a copy of the C++ object,
      which stays Python's own.
    """
    #  void QShaderKey::setSourceVersion(const QShaderVersion &sver)
    self.uglySide.call(
        'ritual_cute_shader_key_set_source_version', self._valueOf(sver))

  @overload(QShader.Variant)
  def setSourceVariant(self, svar: QShader.Variant) -> None:
    """Calls Qt's 'void QShaderKey::setSourceVariant(QShader::Variant
    svar)'."""
    #  void QShaderKey::setSourceVariant(QShader::Variant svar)
    self.uglySide.call(
        'ritual_cute_shader_key_set_source_variant',
        self._namedNumber('svar', svar))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShaderKey:
    """
    Gives a new QShaderKey made by C++'s copy constructor: a C++ object of
    its own, which Python owns, holding what this one holds.
    """
    return QShaderKey(self)

  def __deepcopy__(self, memo: dict) -> QShaderKey:
    """As '__copy__': C++ copies a QShaderKey whole."""
    return QShaderKey(self)

  @overload(THIS)
  def __eq__(self, rhs: QShaderKey) -> bool:
    """
    Calls Qt's 'bool operator==(const QShaderKey &lhs, const QShaderKey
    &rhs)': whether the language, the version and the variant are the
    same.
    """
    #  bool operator==(const QShaderKey &lhs, const QShaderKey &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_key_equal',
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
  def __ne__(self, rhs: QShaderKey) -> bool:
    """
    Calls Qt's 'bool operator!=(const QShaderKey &lhs, const QShaderKey
    &rhs)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QShaderKey &lhs, const QShaderKey &rhs)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_key_equal',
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

  @overload(THIS)
  def __lt__(self, rhs: QShaderKey) -> bool:
    """
    Calls Qt's 'bool operator<(const QShaderKey &lhs, const QShaderKey
    &rhs)': whether this key stands before 'rhs', by the language first,
    then the version, then the variant.
    """
    #  bool operator<(const QShaderKey &lhs, const QShaderKey &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_key_less',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QShaderKey::QShaderKey()', which is
    called at the first use: SPIR-V of version 100, the standard
    variant.
    """
    #  QShaderKey::QShaderKey()
    self._noteCreation(QShaderKey, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_key_new',
    ))

  @overload(QShader.Source, QShaderVersion)
  @overload(QShader.Source, QShaderVersion, QShader.Variant)
  def __init__(
      self,
      s: QShader.Source,
      sver: QShaderVersion,
      svar: QShader.Variant = QShader.Variant.StandardShader,
  ) -> None:
    """
    Calls Qt's 'QShaderKey::QShaderKey(QShader::Source s, const
    QShaderVersion &sver, QShader::Variant svar)' at once, as C++ does:
    Qt reads what it is handed as it is now.

    Parameters
    ----------

    s : QShader.Source
      Passed on as its number.

    sver : QShaderVersion
      Passed on as a value: the key keeps a copy of the C++ object,
      which stays Python's own.

    svar : QShader.Variant
      Passed on as its number. May be left out, as in Qt: it is then
      QShader.Variant.StandardShader.
    """
    #  QShaderKey::QShaderKey(QShader::Source s, const QShaderVersion
    #      &sver, QShader::Variant svar)
    self._noteCreation(QShaderKey, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_key_new_of', self._namedNumber('s', s),
        self._valueOf(sver), self._namedNumber('svar', svar),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QShaderKey) -> None:
    """
    Calls C++'s copy constructor of QShaderKey at once, as C++ does: it
    reads what it is handed as it is now.

    Parameters
    ----------

    other : QShaderKey
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QShaderKey::QShaderKey(const QShaderKey &other)
    self._noteCreation(QShaderKey, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_key_copy', self._valueOf(other),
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


#  Qt's 'QList<QShaderKey>': the list of QShaderKey, which
#  'QList[QShaderKey]' gives, and which 'QShader.availableShaders' hands
#  out. It is made here, so that there is one as soon as there can be a
#  QShaderKey.
QList.createSpecialization(
    QShaderKey, 'value',
    make='ritual_cute_shader_key_list_make',
    add='ritual_cute_shader_key_list_add',
    size='ritual_cute_shader_key_list_size',
    at='ritual_cute_shader_key_list_at',
    drop='ritual_cute_shader_key_list_drop',
)
