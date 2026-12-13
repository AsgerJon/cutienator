"""
QXmlEntityResolver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/qxml.h, Qt 6.12.0. Changes made here are lost, save
#  'resolveEntity', written by hand on 2026-12-06, and '__init__', whose
#  docstring and message were written by hand on 2026-12-12, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import AbstractCute, CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple


class QXmlEntityResolver(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QXmlEntityResolver: a plain Python object standing in
  front of one C++ QXmlEntityResolver.

  What exists
  -----------

  Every function of Qt's QXmlEntityResolver that has a ritual and that Python
  can call so far, 2 names in all: 'errorString', 'resolveEntity'. None can
  be made from Python: one comes out of a function of another class that
  gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlEntityResolver::~QXmlEntityResolver()': the destructor: Python
    never removes a C++ QXmlEntityResolver.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the Cute++ class does not fill in every function it leaves
  open. 'resolveEntity', which takes a type RitualGenerator cannot pass,
  has a ritual written by hand.

  What to expect
  --------------

  - The C++ QXmlEntityResolver is created at the first use, not by
    'QXmlEntityResolver(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QXmlEntityResolver.
  - Each name of Qt's QXmlEntityResolver that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  - Qt's 'resolveEntity', which writes the address of an input source into
    a 'QXmlInputSource *&', is written by hand: 'done, source =
    resolver.resolveEntity(publicId, systemId)' gives back after the bool
    the QXmlInputSource Qt wrote, Python's own, or None where Qt wrote no
    address. Anything but text for either identifier is refused with
    'TypeException'. A class of a program cannot write it anew yet; see
    '__virtual_left_out__'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXmlEntityResolver'

  #  A C++ QXmlEntityResolver Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QXmlEntityResolver'

  #  The functions Qt calls itself that QXmlEntityResolver is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'resolveEntity': (
          'bool QXmlEntityResolver::resolveEntity(const QString &, const '
          'QString &, QXmlInputSource *&)',
      ),
  }

  #  The functions Qt calls itself that QXmlEntityResolver is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'errorString': (
          ('_ZNK18QXmlEntityResolver11errorStringEv',
           ('address', 'text', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def errorString(self) -> str:
    """
    Qt's 'QString QXmlEntityResolver::errorString() const', an abstract
    method: a class built on QXmlEntityResolver writes it, and Qt calls what
    it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlentityresolver.html#errorString

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QXmlEntityResolver, as 'super().errorString()': Qt has no 'errorString'
      of its own to run.
    """
    #  QString QXmlEntityResolver::errorString() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QXmlEntityResolver has no 'errorString' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self._callAs(
        'QXmlEntityResolver',
        'ritual_ZNK18QXmlEntityResolver11errorStringEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Qt's 'QXmlEntityResolver::QXmlEntityResolver()': the class is abstract,
    and its Cute++ class does not fill in 'resolveEntity', which Qt leaves
    open beside 'errorString'. Qt hands that function the place to write the
    input source it makes into, 'QXmlInputSource *&ret', and 'CuteMixin' has
    no kind yet that writes an object a function of Python gives back into
    such a place.

    The road, which needs a file this one is not: a kind 'address given back'
    in 'CuteMixin._turnHanded' and 'CuteMixin._writeReferences'
    (src/cutienator/cute/_cute_mixin.py), handed to no argument, which writes
    the address of the cute object the function gives back after its result
    into the pointer Qt hands, None as no address, and lets go of that object
    as Python's own, as the reader of Qt removes the input source it was
    given. Then, in files of this class alone: in its ritual file, by hand,
    'resolveEntity' in CuteQXmlEntityResolver (its typedef, its place in
    'take', the call handing Python the two texts and the place of 'ret') and
    the constructor 'ritual_ZN18QXmlEntityResolverC1Ev' with its sigil; here,
    'resolveEntity' into '__virtual_functions__' in the shape of the cute
    function, '(done, source) = resolveEntity(publicId, systemId)', out of
    '__virtual_left_out__', and this function. Written by hand on 2026-12-12.
    """
    raise NotImplementedError(
        "'QXmlEntityResolver.__init__' has no cute function yet. Qt's "
        "'QXmlEntityResolver::QXmlEntityResolver()': the class is abstract, "
        "and its Cute++ class does not fill in 'resolveEntity', whose "
        "'QXmlInputSource *&ret' no kind of 'CuteMixin' writes back into "
        "yet; see the docstring.")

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

  def resolveEntity(
      self,
      publicId: str,
      systemId: str,
  ) -> Tuple[bool, Optional[QXmlInputSource]]:
    """
    Calls Qt's 'bool QXmlEntityResolver::resolveEntity(const QString
    &publicId, const QString &systemId, QXmlInputSource *&ret)': 'done,
    source = resolver.resolveEntity(publicId, systemId)'. Written by hand:
    the input source Qt writes into 'ret' is given back after the bool.

    The reader calling this in C++ hands Qt a pointer holding no address,
    and removes the input source Qt writes there once it is read; so does
    Python: the pointer holds no address before the call, and the
    QXmlInputSource Qt wrote is Python's own, removed by Qt's destructor
    when the cute object goes. None, where Qt wrote no address, asks the
    reader to read the entity by its system identifier itself, as Qt's
    QXmlDefaultHandler always does.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlentityresolver.html#resolveEntity

    Parameters
    ----------

    publicId : str
      Passed on as text.

    systemId : str
      Passed on as text.

    Returns
    -------

    Tuple[bool, Optional[QXmlInputSource]]
      What Qt gave back, False to stop the reader with the error
      'errorString' gives, and the input source Qt wrote into 'ret', or
      None.

    Raises
    ------

    TypeException
      'publicId' or 'systemId' is no str: C++ takes only text there.
    """
    #  bool QXmlEntityResolver::resolveEntity(const QString &publicId,
    #      const QString &systemId, QXmlInputSource *&ret)
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from worktoy.waitaminute import TypeException
    from . import QXmlInputSource
    if not isinstance(publicId, str):
      raise TypeException('publicId', publicId, str)
    if not isinstance(systemId, str):
      raise TypeException('systemId', systemId, str)
    ret = ctypes.c_void_p(None)
    done = self._callAs(
        'QXmlEntityResolver',
        'ritual_ZN18QXmlEntityResolver13resolveEntityERK7QStringS2_RP15'
        'QXmlInputSource',
        publicId, systemId, ctypes.addressof(ret),
    )
    if ret.value is None:
      return done, None
    return done, QXmlInputSource._cuteOwning(ret.value)
