"""
SourceApiMap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/qremoteobjectsource.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMetaMethod

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray


class SourceApiMap(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's SourceApiMap: a plain Python object standing in front
  of one C++ SourceApiMap.

  What exists
  -----------

  Every function of Qt's SourceApiMap that has a ritual and that Python can
  call so far, 27 names in all: 'name', 'typeName', 'className', 'enumCount',
  'propertyCount', 'signalCount', 'methodCount', 'sourceEnumIndex',
  'sourcePropertyIndex', 'sourceSignalIndex', 'sourceMethodIndex',
  'signalParameterCount', 'signalParameterType', 'signalSignature',
  'signalParameterNames', 'methodParameterCount', 'methodParameterType',
  'methodSignature', 'methodType', 'methodParameterNames',
  'propertyIndexFromSignal', 'propertyRawIndexFromSignal', 'objectSignature',
  'isDynamic', 'isAdapterSignal', 'isAdapterMethod', 'isAdapterProperty'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  SourceApiMap that Python can read are attributes, 2 in all: 'm_models',
  'm_subclasses'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SourceApiMap::~SourceApiMap()': the destructor: Python never
    removes a C++ SourceApiMap.

  What to expect
  --------------

  - The C++ SourceApiMap is created at the first use, not by
    'SourceApiMap(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ SourceApiMap.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SourceApiMap'

  #  A C++ SourceApiMap Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_SourceApiMap'

  #  The functions Qt calls itself that SourceApiMap is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'name': (
          ('_ZNK12SourceApiMap4nameEv',
           ('address', 'text', ''),
           ()),
      ),
      'typeName': (
          ('_ZNK12SourceApiMap8typeNameEv',
           ('address', 'text', ''),
           ()),
          ('_ZNK12SourceApiMap8typeNameEi',
           ('address', 'value', 'QtCore:QByteArray'),
           (
               ('int', 'number', ''),
           )),
      ),
      'className': (
          ('_ZNK12SourceApiMap9classNameEv',
           ('address', 'value', 'QtCore:QByteArray'),
           ()),
      ),
      'enumCount': (
          ('_ZNK12SourceApiMap9enumCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'propertyCount': (
          ('_ZNK12SourceApiMap13propertyCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'signalCount': (
          ('_ZNK12SourceApiMap11signalCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'methodCount': (
          ('_ZNK12SourceApiMap11methodCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'sourceEnumIndex': (
          ('_ZNK12SourceApiMap15sourceEnumIndexEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'sourcePropertyIndex': (
          ('_ZNK12SourceApiMap19sourcePropertyIndexEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'sourceSignalIndex': (
          ('_ZNK12SourceApiMap17sourceSignalIndexEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'sourceMethodIndex': (
          ('_ZNK12SourceApiMap17sourceMethodIndexEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'signalParameterCount': (
          ('_ZNK12SourceApiMap20signalParameterCountEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'signalParameterType': (
          ('_ZNK12SourceApiMap19signalParameterTypeEii',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'signalSignature': (
          ('_ZNK12SourceApiMap15signalSignatureEi',
           ('address', 'value', 'QtCore:QByteArray'),
           (
               ('int', 'number', ''),
           )),
      ),
      'signalParameterNames': (
          ('_ZNK12SourceApiMap20signalParameterNamesEi',
           ('address', 'list', 'QList|QtCore:QByteArray'),
           (
               ('int', 'number', ''),
           )),
      ),
      'methodParameterCount': (
          ('_ZNK12SourceApiMap20methodParameterCountEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'methodParameterType': (
          ('_ZNK12SourceApiMap19methodParameterTypeEii',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'methodSignature': (
          ('_ZNK12SourceApiMap15methodSignatureEi',
           ('address', 'value', 'QtCore:QByteArray'),
           (
               ('int', 'number', ''),
           )),
      ),
      'methodType': (
          ('_ZNK12SourceApiMap10methodTypeEi',
           ('int', 'enum', 'QtCore:QMetaMethod.MethodType'),
           (
               ('int', 'number', ''),
           )),
      ),
      'methodParameterNames': (
          ('_ZNK12SourceApiMap20methodParameterNamesEi',
           ('address', 'list', 'QList|QtCore:QByteArray'),
           (
               ('int', 'number', ''),
           )),
      ),
      'propertyIndexFromSignal': (
          ('_ZNK12SourceApiMap23propertyIndexFromSignalEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'propertyRawIndexFromSignal': (
          ('_ZNK12SourceApiMap26propertyRawIndexFromSignalEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'objectSignature': (
          ('_ZNK12SourceApiMap15objectSignatureEv',
           ('address', 'value', 'QtCore:QByteArray'),
           ()),
      ),
      'isDynamic': (
          ('_ZNK12SourceApiMap9isDynamicEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isAdapterSignal': (
          ('_ZNK12SourceApiMap15isAdapterSignalEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'isAdapterMethod': (
          ('_ZNK12SourceApiMap15isAdapterMethodEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'isAdapterProperty': (
          ('_ZNK12SourceApiMap17isAdapterPropertyEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SourceApiMap, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_models = Field()
  m_subclasses = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_models.GET
  def _getM_models(self) -> QList[ModelInfo]:
    """
    Reads Qt's data member 'QList<ModelInfo> SourceApiMap::m_models' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SourceApiMap. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<ModelInfo> SourceApiMap::m_models
    address = self.uglySide.call('ritual_get_12SourceApiMap8m_models')
    from . import ModelInfo
    return QList[ModelInfo]._cuteInside(address, self)

  @m_subclasses.GET
  def _getM_subclasses(self) -> QList[SourceApiMap]:
    """
    Reads Qt's data member 'QList<SourceApiMap *> SourceApiMap::m_subclasses'
    in place: what it gives stands for the member itself, and a change made
    through it changes this SourceApiMap. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<SourceApiMap *> SourceApiMap::m_subclasses
    address = self.uglySide.call('ritual_get_12SourceApiMap12m_subclasses')
    return QList[SourceApiMap]._cuteInside(address, self)

  @AbstractCute
  def name(self) -> str:
    """
    Qt's 'QString SourceApiMap::name() const', an abstract method: a class
    built on SourceApiMap writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#name

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().name()': Qt has no 'name' of its own to run.
    """
    #  QString SourceApiMap::name() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'name' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK12SourceApiMap4nameEv')

  @overload()
  @AbstractCute
  def typeName(self) -> str:
    """
    Qt's 'QString SourceApiMap::typeName() const', an abstract method: a
    class built on SourceApiMap writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#typeName

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().typeName()': Qt has no 'typeName' of its own to run.
    """
    #  QString SourceApiMap::typeName() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'typeName' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK12SourceApiMap8typeNameEv')

  @overload(int)
  @AbstractCute
  def typeName(self, index: int) -> QByteArray:
    """
    Qt's 'const QByteArray SourceApiMap::typeName(int index) const', an
    abstract method: a class built on SourceApiMap writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#typeName

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().typeName(index)': Qt has no 'typeName' of its own to run.
    """
    #  const QByteArray SourceApiMap::typeName(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'typeName' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK12SourceApiMap8typeNameEi', index,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def className(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray SourceApiMap::className() const'.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#className

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray SourceApiMap::className() const
    ritual = 'ritual_ZNK12SourceApiMap9classNameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12SourceApiMap9classNameEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @AbstractCute
  def enumCount(self) -> int:
    """
    Qt's 'int SourceApiMap::enumCount() const', an abstract method: a class
    built on SourceApiMap writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#enumCount

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().enumCount()': Qt has no 'enumCount' of its own to run.
    """
    #  int SourceApiMap::enumCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'enumCount' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK12SourceApiMap9enumCountEv')

  @AbstractCute
  def propertyCount(self) -> int:
    """
    Qt's 'int SourceApiMap::propertyCount() const', an abstract method: a
    class built on SourceApiMap writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#propertyCount

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().propertyCount()': Qt has no 'propertyCount' of its own to run.
    """
    #  int SourceApiMap::propertyCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'propertyCount' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK12SourceApiMap13propertyCountEv')

  @AbstractCute
  def signalCount(self) -> int:
    """
    Qt's 'int SourceApiMap::signalCount() const', an abstract method: a class
    built on SourceApiMap writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#signalCount

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().signalCount()': Qt has no 'signalCount' of its own to run.
    """
    #  int SourceApiMap::signalCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'signalCount' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK12SourceApiMap11signalCountEv')

  @AbstractCute
  def methodCount(self) -> int:
    """
    Qt's 'int SourceApiMap::methodCount() const', an abstract method: a class
    built on SourceApiMap writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#methodCount

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().methodCount()': Qt has no 'methodCount' of its own to run.
    """
    #  int SourceApiMap::methodCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'methodCount' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK12SourceApiMap11methodCountEv')

  @overload(int)
  @AbstractCute
  def sourceEnumIndex(self, index: int) -> int:
    """
    Qt's 'int SourceApiMap::sourceEnumIndex(int index) const', an abstract
    method: a class built on SourceApiMap writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#sourceEnumIndex

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().sourceEnumIndex(index)': Qt has no 'sourceEnumIndex' of its
      own to run.
    """
    #  int SourceApiMap::sourceEnumIndex(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'sourceEnumIndex' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK12SourceApiMap15sourceEnumIndexEi', index,
    )

  @overload(int)
  @AbstractCute
  def sourcePropertyIndex(self, index: int) -> int:
    """
    Qt's 'int SourceApiMap::sourcePropertyIndex(int index) const', an
    abstract method: a class built on SourceApiMap writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/sourceapimap.html#sourcePropertyIndex

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().sourcePropertyIndex(index)': Qt has no 'sourcePropertyIndex'
      of its own to run.
    """
    #  int SourceApiMap::sourcePropertyIndex(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'sourcePropertyIndex' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK12SourceApiMap19sourcePropertyIndexEi', index,
    )

  @overload(int)
  @AbstractCute
  def sourceSignalIndex(self, index: int) -> int:
    """
    Qt's 'int SourceApiMap::sourceSignalIndex(int index) const', an abstract
    method: a class built on SourceApiMap writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/sourceapimap.html#sourceSignalIndex

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().sourceSignalIndex(index)': Qt has no 'sourceSignalIndex' of
      its own to run.
    """
    #  int SourceApiMap::sourceSignalIndex(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'sourceSignalIndex' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK12SourceApiMap17sourceSignalIndexEi', index,
    )

  @overload(int)
  @AbstractCute
  def sourceMethodIndex(self, index: int) -> int:
    """
    Qt's 'int SourceApiMap::sourceMethodIndex(int index) const', an abstract
    method: a class built on SourceApiMap writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/sourceapimap.html#sourceMethodIndex

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().sourceMethodIndex(index)': Qt has no 'sourceMethodIndex' of
      its own to run.
    """
    #  int SourceApiMap::sourceMethodIndex(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'sourceMethodIndex' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK12SourceApiMap17sourceMethodIndexEi', index,
    )

  @overload(int)
  @AbstractCute
  def signalParameterCount(self, index: int) -> int:
    """
    Qt's 'int SourceApiMap::signalParameterCount(int index) const', an
    abstract method: a class built on SourceApiMap writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/sourceapimap.html#signalParameterCount

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().signalParameterCount(index)': Qt has no 'signalParameterCount'
      of its own to run.
    """
    #  int SourceApiMap::signalParameterCount(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'signalParameterCount' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK12SourceApiMap20signalParameterCountEi', index,
    )

  @overload(int, int)
  @AbstractCute
  def signalParameterType(self, sigIndex: int, paramIndex: int) -> int:
    """
    Qt's 'int SourceApiMap::signalParameterType(int sigIndex, int paramIndex)
    const', an abstract method: a class built on SourceApiMap writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/sourceapimap.html#signalParameterType

    Parameters
    ----------

    sigIndex : int
      Passed on as it is.

    paramIndex : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().signalParameterType(sigIndex, paramIndex)': Qt has no
      'signalParameterType' of its own to run.
    """
    #  int SourceApiMap::signalParameterType(int sigIndex, int paramIndex)
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'signalParameterType' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK12SourceApiMap19signalParameterTypeEii',
        sigIndex, paramIndex,
    )

  @overload(int)
  @AbstractCute
  def signalSignature(self, index: int) -> QByteArray:
    """
    Qt's 'const QByteArray SourceApiMap::signalSignature(int index) const',
    an abstract method: a class built on SourceApiMap writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#signalSignature

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().signalSignature(index)': Qt has no 'signalSignature' of its
      own to run.
    """
    #  const QByteArray SourceApiMap::signalSignature(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'signalSignature' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK12SourceApiMap15signalSignatureEi', index,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(int)
  @AbstractCute
  def signalParameterNames(self, index: int) -> QList[QByteArray]:
    """
    Qt's 'QByteArrayList SourceApiMap::signalParameterNames(int index)
    const', an abstract method: a class built on SourceApiMap writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/sourceapimap.html#signalParameterNames

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().signalParameterNames(index)': Qt has no 'signalParameterNames'
      of its own to run.
    """
    #  QByteArrayList SourceApiMap::signalParameterNames(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'signalParameterNames' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK12SourceApiMap20signalParameterNamesEi', index,
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @overload(int)
  @AbstractCute
  def methodParameterCount(self, index: int) -> int:
    """
    Qt's 'int SourceApiMap::methodParameterCount(int index) const', an
    abstract method: a class built on SourceApiMap writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/sourceapimap.html#methodParameterCount

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().methodParameterCount(index)': Qt has no 'methodParameterCount'
      of its own to run.
    """
    #  int SourceApiMap::methodParameterCount(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'methodParameterCount' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK12SourceApiMap20methodParameterCountEi', index,
    )

  @overload(int, int)
  @AbstractCute
  def methodParameterType(self, methodIndex: int, paramIndex: int) -> int:
    """
    Qt's 'int SourceApiMap::methodParameterType(int methodIndex, int
    paramIndex) const', an abstract method: a class built on SourceApiMap
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/sourceapimap.html#methodParameterType

    Parameters
    ----------

    methodIndex : int
      Passed on as it is.

    paramIndex : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().methodParameterType(methodIndex, paramIndex)': Qt has no
      'methodParameterType' of its own to run.
    """
    #  int SourceApiMap::methodParameterType(int methodIndex, int paramIndex)
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'methodParameterType' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK12SourceApiMap19methodParameterTypeEii',
        methodIndex, paramIndex,
    )

  @overload(int)
  @AbstractCute
  def methodSignature(self, index: int) -> QByteArray:
    """
    Qt's 'const QByteArray SourceApiMap::methodSignature(int index) const',
    an abstract method: a class built on SourceApiMap writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#methodSignature

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().methodSignature(index)': Qt has no 'methodSignature' of its
      own to run.
    """
    #  const QByteArray SourceApiMap::methodSignature(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'methodSignature' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK12SourceApiMap15methodSignatureEi', index,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(int)
  @AbstractCute
  def methodType(self, index: int) -> QMetaMethod.MethodType:
    """
    Qt's 'QMetaMethod::MethodType SourceApiMap::methodType(int index) const',
    an abstract method: a class built on SourceApiMap writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#methodType

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QMetaMethod.MethodType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QMetaMethod.MethodType(number)' gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().methodType(index)': Qt has no 'methodType' of its own to run.
    """
    #  QMetaMethod::MethodType SourceApiMap::methodType(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'methodType' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QMetaMethod.MethodType(self.uglySide.call(
        'ritual_ZNK12SourceApiMap10methodTypeEi', index,
    ))

  @overload(int)
  @AbstractCute
  def methodParameterNames(self, index: int) -> QList[QByteArray]:
    """
    Qt's 'QByteArrayList SourceApiMap::methodParameterNames(int index)
    const', an abstract method: a class built on SourceApiMap writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/sourceapimap.html#methodParameterNames

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().methodParameterNames(index)': Qt has no 'methodParameterNames'
      of its own to run.
    """
    #  QByteArrayList SourceApiMap::methodParameterNames(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'methodParameterNames' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK12SourceApiMap20methodParameterNamesEi', index,
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @overload(int)
  @AbstractCute
  def propertyIndexFromSignal(self, index: int) -> int:
    """
    Qt's 'int SourceApiMap::propertyIndexFromSignal(int index) const', an
    abstract method: a class built on SourceApiMap writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/sourceapimap.html#propertyIndexFromSignal

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().propertyIndexFromSignal(index)': Qt has no
      'propertyIndexFromSignal' of its own to run.
    """
    #  int SourceApiMap::propertyIndexFromSignal(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'propertyIndexFromSignal' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK12SourceApiMap23propertyIndexFromSignalEi', index,
    )

  @overload(int)
  @AbstractCute
  def propertyRawIndexFromSignal(self, index: int) -> int:
    """
    Qt's 'int SourceApiMap::propertyRawIndexFromSignal(int index) const', an
    abstract method: a class built on SourceApiMap writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/sourceapimap.html#propertyRawIndexFromSignal

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().propertyRawIndexFromSignal(index)': Qt has no
      'propertyRawIndexFromSignal' of its own to run.
    """
    #  int SourceApiMap::propertyRawIndexFromSignal(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'propertyRawIndexFromSignal'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK12SourceApiMap26propertyRawIndexFromSignalEi', index,
    )

  @AbstractCute
  def objectSignature(self) -> QByteArray:
    """
    Qt's 'QByteArray SourceApiMap::objectSignature() const', an abstract
    method: a class built on SourceApiMap writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#objectSignature

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on SourceApiMap, as
      'super().objectSignature()': Qt has no 'objectSignature' of its own to
      run.
    """
    #  QByteArray SourceApiMap::objectSignature() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's SourceApiMap has no 'objectSignature' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK12SourceApiMap15objectSignatureEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def isDynamic(self) -> bool:
    """
    Calls Qt's 'bool SourceApiMap::isDynamic() const'.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#isDynamic
    """
    #  bool SourceApiMap::isDynamic() const
    ritual = 'ritual_ZNK12SourceApiMap9isDynamicEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12SourceApiMap9isDynamicEv'
    return self.uglySide.call(ritual)

  @overload(int)
  def isAdapterSignal(self, a0: int) -> bool:
    """
    Calls Qt's 'bool SourceApiMap::isAdapterSignal(int a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#isAdapterSignal

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  bool SourceApiMap::isAdapterSignal(int a0) const
    ritual = 'ritual_ZNK12SourceApiMap15isAdapterSignalEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12SourceApiMap15isAdapterSignalEi'
    return self.uglySide.call(ritual, a0)

  @overload(int)
  def isAdapterMethod(self, a0: int) -> bool:
    """
    Calls Qt's 'bool SourceApiMap::isAdapterMethod(int a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#isAdapterMethod

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  bool SourceApiMap::isAdapterMethod(int a0) const
    ritual = 'ritual_ZNK12SourceApiMap15isAdapterMethodEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12SourceApiMap15isAdapterMethodEi'
    return self.uglySide.call(ritual, a0)

  @overload(int)
  def isAdapterProperty(self, a0: int) -> bool:
    """
    Calls Qt's 'bool SourceApiMap::isAdapterProperty(int a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/sourceapimap.html#isAdapterProperty

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  bool SourceApiMap::isAdapterProperty(int a0) const
    ritual = 'ritual_ZNK12SourceApiMap17isAdapterPropertyEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12SourceApiMap17isAdapterPropertyEi'
    return self.uglySide.call(ritual, a0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_models.SET
  def _setM_models(self, value: QList[ModelInfo]) -> None:
    """
    Writes Qt's data member 'QList<ModelInfo> SourceApiMap::m_models'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ModelInfo
    if isinstance(value, (list, tuple)):
      value = QList[ModelInfo](value)
    if not isinstance(value, QList[ModelInfo]):
      raise TypeException('m_models', value, QList[ModelInfo])
    #  writes the data member QList<ModelInfo> SourceApiMap::m_models
    self.uglySide.call(
        'ritual_set_12SourceApiMap8m_models', self._valueOf(value),
    )

  @m_subclasses.SET
  def _setM_subclasses(self, value: QList[SourceApiMap]) -> None:
    """
    Writes Qt's data member 'QList<SourceApiMap *>
    SourceApiMap::m_subclasses'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[SourceApiMap](value)
    if not isinstance(value, QList[SourceApiMap]):
      raise TypeException('m_subclasses', value, QList[SourceApiMap])
    #  writes the data member QList<SourceApiMap *>
    #      SourceApiMap::m_subclasses
    self.uglySide.call(
        'ritual_set_12SourceApiMap12m_subclasses', self._valueOf(value),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'SourceApiMap::SourceApiMap()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/sourceapimap.html#SourceApiMap
    """
    #  SourceApiMap::SourceApiMap()
    self._noteCreation(SourceApiMap, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN12SourceApiMapC1Ev',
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


#  Qt's 'QList<SourceApiMap *>': the list of SourceApiMap, which
#  'QList[SourceApiMap]' gives. It is made here, so that there is one as soon
#  as there can be a SourceApiMap.
QList.createSpecialization(
    SourceApiMap, 'address',
    make='ritual_list_make_SourceApiMap_ptr',
    add='ritual_list_add_SourceApiMap_ptr',
    size='ritual_list_size_SourceApiMap_ptr',
    at='ritual_list_at_SourceApiMap_ptr',
    drop='ritual_list_drop_SourceApiMap_ptr',
)
