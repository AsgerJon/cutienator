"""
CharLike is the class of 'char', the type that stands in a signature where Qt
takes one 'char' of C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from ._bytes_like import BytesLike

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class CharLike(type):
  """
  The class of 'char', the one type of it, which stands in a signature where
  Qt takes one 'char'. C++ has no letters there but numbers of one byte: it
  makes a 'char' of a number by itself, as in 'array.fill(0)'. So these are
  one 'char':

    array.fill('A')       # a letter of Latin-1, whose number is one byte
    array.fill(65)        # a number from 0 to 255
    array.fill(b'A')      # one byte, as bytes, a bytearray, a memoryview or
                          # a QByteArray

  A function names 'char' in its signature and hands what it was given to
  'byteOf':

    @overload(char)
    def fill(self, c: Union[str, int, bytes]) -> ...:
      ... char.byteOf('c', c) ...

  What to expect
  --------------

  - A text of any length and any whole number are taken by the signature, and
    'byteOf' refuses with ValueError what is not one 'char'. So a wrong value
    is told apart from a wrong type.
  - Two bytes and more, or none, are not taken by the signature: many
    functions of Qt have a form for a QByteArrayView beside the one for a
    'char', which takes them.
  - A bool is refused, though Python has it for an int.
  """

  def __instancecheck__(cls, value: Any) -> bool:
    """Says whether a function taking a 'char' is handed something to make
    one of, or to refuse for its value."""
    if isinstance(value, (str, int)):
      return not isinstance(value, bool)
    if BytesLike._isOf(type(value), ('QByteArray',)):
      return value.size() == 1
    return BytesLike.isBytes(value) and memoryview(value).nbytes == 1

  def byteOf(cls, name: str, value: Any) -> bytes:
    """
    Gives the one byte C++ has for what a function was handed for a 'char',
    as a ritual takes it.

    Parameters
    ----------

    name : str
      The name of the argument, for the words of the error.

    value : Any
      What the function was handed, which its signature took.

    Raises
    ------

    ValueError
      It is a number below 0 or above 255, a text that is not one letter, or
      a letter Latin-1 does not have.
    """
    if isinstance(value, int):
      if not 0 <= value <= 255:
        infoSpec = """'%s' takes a number from 0 to 255, one byte, not
        %d."""
        info = infoSpec % (name, value)
        raise ValueError(' '.join(info.split()))
      return bytes((value,))
    if not isinstance(value, str):
      return bytes(value)
    if len(value) != 1:
      raise ValueError("'%s' takes a 'str' of one letter." % name)
    return value.encode('latin-1')


char = CharLike('char', (), {
    '__module__': __name__,
    '__doc__': "Takes what stands for one 'char' of C++; see 'CharLike'."})
