"""
Qt3DCore::QBackendNodeMapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/qbackendnode.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from .. import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QBackendNodeMapper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QBackendNodeMapper: a plain Python object
  standing in front of one C++ Qt3DCore::QBackendNodeMapper.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QBackendNodeMapper that has a ritual and
  that Python can call so far, 3 names in all: 'create', 'get', 'destroy'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QBackendNodeMapper::~QBackendNodeMapper()': the
    destructor: Python never removes a C++ Qt3DCore::QBackendNodeMapper.

  What to expect
  --------------

  - The C++ Qt3DCore::QBackendNodeMapper is created at the first use, not by
    'Qt3DCore::QBackendNodeMapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QBackendNodeMapper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QBackendNodeMapper'

  #  A C++ Qt3DCore::QBackendNodeMapper Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QBackendNodeMapper'

  #  The functions Qt calls itself that Qt3DCore::QBackendNodeMapper is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'create': (
          ('_ZNK8Qt3DCore18QBackendNodeMapper6createENS_7QNodeIdE',
           ('address', 'address', 'Qt3DCore:Qt3DCore.QBackendNode'),
           (
               ('address', 'value', 'Qt3DCore:Qt3DCore.QNodeId'),
           )),
      ),
      'get': (
          ('_ZNK8Qt3DCore18QBackendNodeMapper3getENS_7QNodeIdE',
           ('address', 'address', 'Qt3DCore:Qt3DCore.QBackendNode'),
           (
               ('address', 'value', 'Qt3DCore:Qt3DCore.QNodeId'),
           )),
      ),
      'destroy': (
          ('_ZNK8Qt3DCore18QBackendNodeMapper7destroyENS_7QNodeIdE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'Qt3DCore:Qt3DCore.QNodeId'),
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

  @overload(WAIT['Qt3DCore.QNodeId'])
  @AbstractCute
  def create(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Qt's 'QBackendNode *Qt3DCore::QBackendNodeMapper::create(QNodeId id)
    const', an abstract method: a class built on QBackendNodeMapper writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qbackendnodemapper.html#create

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DCore.QBackendNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QBackendNodeMapper, as 'super().create(id)': Qt has no 'create' of its
      own to run.
    """
    #  QBackendNode *Qt3DCore::QBackendNodeMapper::create(QNodeId id) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's Qt3DCore::QBackendNodeMapper has no 'create' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore18QBackendNodeMapper6createENS_7QNodeIdE',
        self._valueOf(id),
    )
    return Qt3DCore.QBackendNode._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  @AbstractCute
  def get(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Qt's 'QBackendNode *Qt3DCore::QBackendNodeMapper::get(QNodeId id) const',
    an abstract method: a class built on QBackendNodeMapper writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qbackendnodemapper.html#get

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DCore.QBackendNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QBackendNodeMapper, as 'super().get(id)': Qt has no 'get' of its own to
      run.
    """
    #  QBackendNode *Qt3DCore::QBackendNodeMapper::get(QNodeId id) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's Qt3DCore::QBackendNodeMapper has no 'get' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore18QBackendNodeMapper3getENS_7QNodeIdE',
        self._valueOf(id),
    )
    return Qt3DCore.QBackendNode._cuteAt(address)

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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QBackendNodeMapper::QBackendNodeMapper()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qbackendnodemapper.html
    """
    #  Qt3DCore::QBackendNodeMapper::QBackendNodeMapper()
    self._noteCreation(QBackendNodeMapper, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore18QBackendNodeMapperC1Ev',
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

  @overload(WAIT['Qt3DCore.QNodeId'])
  @AbstractCute
  def destroy(self, id: Qt3DCore.QNodeId) -> None:
    """
    Qt's 'void Qt3DCore::QBackendNodeMapper::destroy(QNodeId id) const', an
    abstract method: a class built on QBackendNodeMapper writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qbackendnodemapper.html#destroy

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QBackendNodeMapper, as 'super().destroy(id)': Qt has no 'destroy' of
      its own to run.
    """
    #  void Qt3DCore::QBackendNodeMapper::destroy(QNodeId id) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's Qt3DCore::QBackendNodeMapper has no 'destroy' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZNK8Qt3DCore18QBackendNodeMapper7destroyENS_7QNodeIdE',
        self._valueOf(id),
    )
