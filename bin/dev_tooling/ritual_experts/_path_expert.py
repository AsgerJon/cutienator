"""PathExpert says how a path of the C++ library crosses,
'std::filesystem::path': as text."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from . import CppText, TypeExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

  Record = Dict[str, Any]
  Taken = Tuple[str, str, Tuple[str, ...]]
  Given = Tuple[str, str, str, Tuple[str, ...]]


class PathExpert(TypeExpert):
  """
  Says how a path of the C++ library crosses, 'std::filesystem::path',
  in 'std::filesystem::path' and 'const std::filesystem::path &': as
  Qt's QString, its word in the sigil 'text', so that Python hands and
  gets a plain 'str'. The ritual makes the path of the text, and the
  text of a path Qt gives, as Qt does itself, by
  'QtPrivate::toFilesystemPath' and 'QtPrivate::fromFilesystemPath' of
  'qfile.h'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The path, as the compiler writes it.
  __path_name__ = 'std::filesystem::path'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getKinds(self) -> Tuple[str, ...]:
    """Gives the one kind of record this expert gives."""
    return ('path',)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def claims(self, written: str, plain: str) -> bool:
    """Claims the path as a value or as a reference not to change."""
    bare = CppText.stripReadOnly(plain.strip())
    names = (self.__path_name__, 'std::filesystem::__cxx11::path')
    return bare in names

  def findPassing(self, written: str, plain: str) -> Optional[Record]:
    """Says that the path crosses as text."""
    return dict(kind='path', word='text', className=self.__path_name__)

  def writeTaken(self, name: str, written: str, passing: Record) -> Taken:
    """The path is made of the text for the call."""
    handed = 'QtPrivate::toFilesystemPath(*%s)' % name
    return 'const QString *', handed, ('QString', 'QFile')

  def writeGiven(self, given: str, giving: Record) -> Given:
    """The text of the path Qt gives is made here, and goes back."""
    opening = 'return new QString(QtPrivate::fromFilesystemPath('
    return 'QString *', opening, ')));', ('QString', 'QFile')
