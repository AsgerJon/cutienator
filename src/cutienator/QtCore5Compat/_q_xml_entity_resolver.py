"""
QXmlEntityResolver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/qxml.h, Qt 6.12.0. Changes made here are lost, save
#  'resolveEntity', written by hand on 2026-12-06, and '__init__',
#  '__virtual_functions__' (with resolveEntity), '__doc__', written by
#  hand on 2026-12-14, and kept by hand; see bin/dev_tooling/by_hand.txt.
#  Taken out by hand on 2026-12-14: '__virtual_left_out__', which held the
#  function resolveEntity alone, now among the virtual functions.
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
  can call so far, 2 names in all: 'errorString', 'resolveEntity'. It can be
  made from Python, by a class of a program that writes both; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlEntityResolver::~QXmlEntityResolver()': the destructor: Python
    never removes a C++ QXmlEntityResolver.

  What has no ritual
  ------------------

  None of the 4 functions Qt declares. 'resolveEntity', which takes a type
  RitualGenerator cannot pass, has a ritual written by hand, and so has
  the constructor, of the Cute++ class.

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
  - Qt's 'resolveEntity', which writes the address of an input source into
    a 'QXmlInputSource *&', is written by hand: 'done, source =
    resolver.resolveEntity(publicId, systemId)' gives back after the bool
    the QXmlInputSource Qt wrote, Python's own, or None where Qt wrote no
    address. Anything but text for either identifier is refused with
    'TypeException'.
  - A class of a program built on QXmlEntityResolver writes 'errorString'
    and 'resolveEntity', worktoy's abstract methods, and the reader it is
    set on ('QXmlReader.setEntityResolver') calls what it wrote. Its
    'resolveEntity' takes the two identifiers and gives back what the
    cute function gives: whether the reader goes on, then a
    QXmlInputSource the program made and still owns, or None for the
    reader to read the entity itself. Qt takes that input source as its
    own and removes it once read, so Python lets go of it; one Qt holds
    already is refused. Written by hand on 2026-12-14 (the ledger's P46),
    on the kind 'address given back' of 'CuteMixin'; until then no class
    could write it, and none could be made. Keep the resolver for as
    long as a reader has it.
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
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes. 'resolveEntity' written by hand on
  #  2026-12-14: the function of the program takes the two identifiers,
  #  and the input source it gives back after its result is written into
  #  the pointer Qt hands, for Qt to take as its own.
  __virtual_functions__ = {
      'errorString': (
          ('_ZNK18QXmlEntityResolver11errorStringEv',
           ('address', 'text', ''),
           ()),
      ),
      'resolveEntity': (
          ('_ZN18QXmlEntityResolver13resolveEntityERK7QStringS2_RP15QXmlInpu'
           'tSource',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
               ('address', 'text', ''),
               ('address', 'address given back',
                'QtCore5Compat:QXmlInputSource'),
           )),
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

  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QXmlEntityResolver::QXmlEntityResolver()', which is called at the
    first use. Written by hand on 2026-12-14 (the ledger's P46), on a
    ritual written by hand; until then a stub.

    Qt's own words: https://doc.qt.io/qt-6/qxmlentityresolver.html

    QXmlEntityResolver has two abstract methods, 'errorString' and
    'resolveEntity', so worktoy refuses 'QXmlEntityResolver()' itself with
    'MissingImplementation': only an object of a class built on it that
    writes both is made, and the C++ object of a Cute++ class calls what
    it wrote.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from ..occult import Rituals
    #  QXmlEntityResolver::QXmlEntityResolver()
    self._noteCreation(QXmlEntityResolver, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN18QXmlEntityResolverC1Ev'))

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

  @AbstractCute
  def resolveEntity(
      self,
      publicId: str,
      systemId: str,
  ) -> Tuple[bool, Optional[QXmlInputSource]]:
    """
    Qt's 'bool QXmlEntityResolver::resolveEntity(const QString &publicId,
    const QString &systemId, QXmlInputSource *&ret)', an abstract method:
    a class built on QXmlEntityResolver writes it, and Qt calls what it
    wrote; no object is made of a class that leaves it unwritten (since
    2026-12-14, the ledger's P46; see 'AbstractCute' and the class
    docstring). Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt: 'done, source =
    resolver.resolveEntity(publicId, systemId)'. Written by hand: the
    input source Qt writes into 'ret' is given back after the bool.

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

    NotImplementedError
      Called on an object of a class of a program built on
      QXmlEntityResolver, as 'super().resolveEntity(...)': Qt has no
      'resolveEntity' of its own to run.
    """
    #  bool QXmlEntityResolver::resolveEntity(const QString &publicId,
    #      const QString &systemId, QXmlInputSource *&ret)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QXmlEntityResolver has no 'resolveEntity' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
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
