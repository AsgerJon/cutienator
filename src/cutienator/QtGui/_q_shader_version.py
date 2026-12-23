"""
QShaderVersion binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QShaderVersion in
#  'rhi/qshader.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteFlags, CuteMixin, MetaCute
from ..occult import Rituals


class QShaderVersion(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QShaderVersion: the version of the language one
  form of a shader is written in, as 440 of GLSL, 300 of the GLSL of
  OpenGL ES, 50 of HLSL. A 'QShaderKey' holds one, beside the language
  and the variant.

  A program makes one, as in C++: 'QShaderVersion(440)', or
  'QShaderVersion(300, QShaderVersion.Flag.GlslEs)'; 'QShaderVersion()'
  is version 100 with no flags. C++ hands one around as a copy, so
  every C++ object behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'version', 'setVersion', 'flags', 'setFlags', '__eq__', '__ne__' and
  '__lt__', and the enumerating class 'Flag'. It can be made from
  Python, in 4 ways; see '__init__'.

  What to expect
  --------------

  - Two are equal where the version and the flags are; one is less
    than another where its version is less, and with the same version
    where it has no flags and the other has: Qt's '<', by which the
    keys of a shader are sorted. Python's '>' is that turned round; Qt
    has no '<=' and no '>='.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.

  What is left out, and why
  -------------------------

  - Qt's 'qHash' of a QShaderVersion: no cute class takes Qt's hash,
    and a QShaderVersion is no key of a dict or member of a set.
  """

  class Flag(CuteFlags):
    """
    The flags enum 'QShaderVersion::Flag' of Qt, with the 1 name Qt
    gives in it. Qt names the type of its combinations
    'QShaderVersion::Flags'.
    """

    GlslEs = 0x1

  Flags = Flag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShaderVersion'

  #  What C++ makes a QShaderVersion of, unasked, where a QShaderVersion is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QShaderVersion is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_shader_version_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def version(self) -> int:
    """Calls Qt's 'int QShaderVersion::version() const'."""
    #  int QShaderVersion::version() const
    return self.uglySide.call('ritual_cute_shader_version_version')

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QShaderVersion::flags() const'.

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QShaderVersion::flags() const
    return QShaderVersion.Flags(self.uglySide.call(
        'ritual_cute_shader_version_flags',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setVersion(self, v: int) -> None:
    """Calls Qt's 'void QShaderVersion::setVersion(int v)'."""
    #  void QShaderVersion::setVersion(int v)
    self.uglySide.call('ritual_cute_shader_version_set_version', v)

  @overload(Flags)
  def setFlags(self, f: Flags) -> None:
    """Calls Qt's 'void QShaderVersion::setFlags(Flags f)'."""
    #  void QShaderVersion::setFlags(Flags f)
    self.uglySide.call(
        'ritual_cute_shader_version_set_flags', self._namedNumber('f', f))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShaderVersion:
    """
    Gives a new QShaderVersion made by C++'s copy constructor: a C++ object
    of its own, which Python owns, holding what this one holds.
    """
    return QShaderVersion(self)

  def __deepcopy__(self, memo: dict) -> QShaderVersion:
    """As '__copy__': C++ copies a QShaderVersion whole."""
    return QShaderVersion(self)

  @overload(THIS)
  def __eq__(self, rhs: QShaderVersion) -> bool:
    """
    Calls Qt's 'bool operator==(const QShaderVersion &lhs, const
    QShaderVersion &rhs)': whether the version and the flags are the
    same.
    """
    #  bool operator==(const QShaderVersion &lhs, const QShaderVersion
    #      &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_version_equal',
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
  def __ne__(self, rhs: QShaderVersion) -> bool:
    """
    Calls Qt's 'bool operator!=(const QShaderVersion &lhs, const
    QShaderVersion &rhs)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QShaderVersion &lhs, const QShaderVersion
    #      &rhs)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_version_equal',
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
  def __lt__(self, rhs: QShaderVersion) -> bool:
    """
    Calls Qt's 'bool operator<(const QShaderVersion &lhs, const
    QShaderVersion &rhs)': whether this version is less, and with the
    same version whether this one has no flags and 'rhs' has.
    """
    #  bool operator<(const QShaderVersion &lhs, const QShaderVersion
    #      &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_version_less',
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
    Notes what was given, for Qt's 'QShaderVersion::QShaderVersion()',
    which is called at the first use: version 100, no flags.
    """
    #  QShaderVersion::QShaderVersion()
    self._noteCreation(QShaderVersion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_version_new',
    ))

  @overload(int)
  @overload(int, Flags)
  def __init__(self, v: int, f: Flags = Flags(0)) -> None:
    """
    Notes what was given, for Qt's 'QShaderVersion::QShaderVersion(int v,
    Flags f)', which is called at the first use.

    Parameters
    ----------

    v : int
      The version, passed on as it is.

    f : Flags
      Passed on as its number. May be left out, as in Qt: it is then no
      flags.
    """
    #  QShaderVersion::QShaderVersion(int v, Flags f)
    number = self._namedNumber('f', f)
    self._noteCreation(QShaderVersion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_version_new_of', v, number,
    ))

  @overload(THIS)
  def __init__(self, other: QShaderVersion) -> None:
    """
    Calls C++'s copy constructor of QShaderVersion at once, as C++ does:
    it reads what it is handed as it is now.

    Parameters
    ----------

    other : QShaderVersion
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QShaderVersion::QShaderVersion(const QShaderVersion &other)
    self._noteCreation(QShaderVersion, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_shader_version_copy', self._valueOf(other),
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
