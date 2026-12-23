"""
BytesLike is the class of the types that stand in a signature for a
QByteArray, a QByteArrayView and a QCborValue, and take Python's own bytes
there.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

#  What Python has for a row of bytes.
_BYTES = (bytes, bytearray, memoryview)


class BytesLike(type):
  """
  The class of the types that stand in a signature in the place of
  'QByteArray' and of 'QByteArrayView', and take what Python has for a row
  of bytes as well: 'bytes', a 'bytearray' and a 'memoryview'. On his word
  of 2026-12-15: a function of Qt that takes a QByteArray takes
  'b"display"' as it is, as in PySide6.

    QCryptographicHash.hash(b'some data', algorithm)
    QImage.fromData(file.read())
    {Qt.ItemDataRole.DisplayRole: b'name'}    # what 'roleNames' gives

  You never use one. 'CuteSpace' puts beside each form of a cute function
  that names one of the two classes a second form naming its type here, and
  the function is then handed a cute object made of the bytes. Lists, maps,
  signals, the data members of a struct and what a function of a program
  gives back to Qt ask 'fit' for the same.

  What to expect
  --------------

  - Bytes are no text. worktoy turns 'bytes' into a 'str' where nothing
    else takes them, and many functions of Qt have a form for text, or for
    one letter, beside the one for bytes. The form here comes first, so
    'array.indexOf(b"bc")' looks for both bytes, and
    'QSvgRenderer(b"<svg...")' reads the picture and not a file of that
    name. A function with no form for a QByteArray goes on taking bytes as
    text.
  - Where a QByteArrayView is taken a QByteArray is as well, as in C++.
  - A text is never made bytes: 'QByteArray("display")' says it, and has the
    text in UTF-8.
  - A QByteArray made here is a copy. A QByteArrayView reads the bytes where
    they are and holds them; whatever keeps the view holds the view.
  - C++ makes a QCborValue of a QByteArray by itself, one that holds bytes
    and no text. Where a QCborValue is taken bytes are such a value, so
    'QCborMap.value(b"x")' looks for the bytes and 'value("x")' for the
    text.
  """

  #  The type standing for each of those classes, by the name of the class
  #  of Qt, made as each is first asked for.
  __made_types__ = dict()  # type: Dict[str, type]

  #  The classes of Qt whose objects each takes, its own first.
  __taken_classes__ = {
      'QByteArray': ('QByteArray',),
      'QByteArrayView': ('QByteArrayView', 'QByteArray'),
      'QCborValue': ('QCborValue', 'QByteArray'),
  }  # type: Dict[str, Tuple[str, ...]]

  #  On each type, the name of the class it stands for.
  __byte_class__ = None  # type: Optional[str]

  @staticmethod
  def isBytes(value: Any) -> bool:
    """Says whether something is what Python has for a row of bytes."""
    return isinstance(value, _BYTES)

  @staticmethod
  def isForm(sig: Any) -> bool:
    """Says whether a signature is one 'CuteSpace' put beside a form a
    class body wrote, for Python's bytes."""
    return any(isinstance(each, BytesLike) for each in sig.getRawTypes())

  @staticmethod
  def getWrittenSigs(dispatcher: Any) -> List[Any]:
    """
    Gives the signatures of a dispatcher as its class body wrote them,
    without those for Python's bytes: what a signal and the slots of a
    class go by.
    """
    return [sig for sig in dispatcher._getDeclaredSigs()
            if not BytesLike.isForm(sig)]

  @staticmethod
  def _isOf(cuteClass: type, names: Tuple[str, ...]) -> bool:
    """Says whether a class is, or is built on, the cute class of one of
    the classes of Qt named. None of them has to be brought in for it."""
    for one in cuteClass.__mro__:
      if one.__dict__.get('__qt_class__', None) in names:
        return True
    return False

  @classmethod
  def typeFor(mcls, byteClass: str) -> type:
    """Gives the type standing for one of the classes above, by the name
    of the class of Qt."""
    try:
      return mcls.__made_types__[byteClass]
    except KeyError:
      made = mcls('%s or bytes' % byteClass, (), {
          '__byte_class__': byteClass, '__module__': __name__,
          '__doc__': "Takes what stands for Qt's '%s'." % byteClass})
      mcls.__made_types__[byteClass] = made
      return made

  @classmethod
  def fit(mcls, wanted: Any, value: Any) -> Any:
    """
    Gives what is handed where a class is wanted: a new cute QByteArray,
    QByteArrayView or QCborValue where one of those is wanted and Python's
    bytes were given, or a QByteArray for one of the last two; and the very
    same thing else, fitting or not, for the caller to look at.

    Parameters
    ----------

    wanted : Any
      The class, or anything else, for which nothing is changed.

    value : Any
      What was given.
    """
    if not isinstance(wanted, type):
      return value
    byteClass = wanted.__dict__.get('__qt_class__', None)
    if byteClass not in mcls.__taken_classes__:
      return value
    if isinstance(value, wanted):
      return value
    stands = mcls.typeFor(byteClass)
    return stands.make(value) if isinstance(value, stands) else value

  def make(cls, value: Any) -> Any:
    """Gives what is of the class this type stands for as it is, and a new
    cute object of that class for anything else the type takes."""
    byteClass = cls.__byte_class__
    if BytesLike._isOf(type(value), (byteClass,)):
      return value
    from ..QtCore import QByteArray, QByteArrayView
    if byteClass == 'QByteArrayView':
      return QByteArrayView._viewOf(value)
    if not BytesLike._isOf(type(value), ('QByteArray',)):
      value = QByteArray(value if type(value) is bytes else bytes(value))
    if byteClass == 'QByteArray':
      return value
    from ..QtCore import QCborValue
    return QCborValue(value)

  def __instancecheck__(cls, value: Any) -> bool:
    """Says whether a function taking the class this type stands for is
    handed something it takes."""
    if isinstance(value, _BYTES):
      return True
    return BytesLike._isOf(
        type(value), BytesLike.__taken_classes__[cls.__byte_class__])
