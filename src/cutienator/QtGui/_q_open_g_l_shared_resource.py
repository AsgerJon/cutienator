"""
QOpenGLSharedResource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qopenglcontext_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QOpenGLSharedResource to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QOpenGLContext, QOpenGLContextGroup
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']
  QOpenGLContextGroup = WAIT['QOpenGLContextGroup']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLSharedResource(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLSharedResource: a plain Python object standing
  in front of one C++ QOpenGLSharedResource.

  What exists
  -----------

  Every function of Qt's QOpenGLSharedResource that has a ritual and that
  Python can call so far, 4 names in all: 'group', 'free',
  'invalidateResource', 'freeResource'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QOpenGLSharedResource that Python
  can read are attributes, 1 in all: 'm_group'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLSharedResource::~QOpenGLSharedResource()': the destructor:
    Python never removes a C++ QOpenGLSharedResource.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QOpenGLSharedResource is created at the first use, not by
    'QOpenGLSharedResource(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLSharedResource.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLSharedResource'

  #  What C++ makes a QOpenGLSharedResource of, unasked, where a
  #  QOpenGLSharedResource is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QOpenGLSharedResource is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QOpenGLContextGroup',)

  #  A C++ QOpenGLSharedResource Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLSharedResource'

  #  The functions Qt calls itself that QOpenGLSharedResource is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'invalidateResource': (
          ('_ZN21QOpenGLSharedResource18invalidateResourceEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'freeResource': (
          ('_ZN21QOpenGLSharedResource12freeResourceEP14QOpenGLContext',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QOpenGLContext'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLSharedResource, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_group = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_group.GET
  def _getM_group(self) -> Optional[QOpenGLContextGroup]:
    """
    Reads Qt's data member 'QOpenGLContextGroup *
    QOpenGLSharedResource::m_group'.
    """
    #  reads the data member QOpenGLContextGroup *
    #      QOpenGLSharedResource::m_group
    address = self.uglySide.call(
        'ritual_get_21QOpenGLSharedResource7m_group',
    )
    from . import QOpenGLContextGroup
    return QOpenGLContextGroup._cuteAt(address)

  def group(self) -> Optional[QOpenGLContextGroup]:
    """
    Calls Qt's 'QOpenGLContextGroup *QOpenGLSharedResource::group() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglsharedresource.html#group

    Returns
    -------

    Optional[QOpenGLContextGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContextGroup *QOpenGLSharedResource::group() const
    address = self.uglySide.call('ritual_ZNK21QOpenGLSharedResource5groupEv')
    from . import QOpenGLContextGroup
    return QOpenGLContextGroup._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_group.SET
  def _setM_group(self, value: QOpenGLContextGroup) -> None:
    """
    Writes Qt's data member 'QOpenGLContextGroup *
    QOpenGLSharedResource::m_group'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLContextGroup
    if not isinstance(value, (QOpenGLContextGroup, NoneType)):
      raise TypeException('m_group', value, QOpenGLContextGroup, NoneType)
    #  writes the data member QOpenGLContextGroup *
    #      QOpenGLSharedResource::m_group
    self.uglySide.call(
        'ritual_set_21QOpenGLSharedResource7m_group', self._addressOf(value),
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

  @overload(QOpenGLContextGroup)
  @overload(NoneType)
  def __init__(self, group: Optional[QOpenGLContextGroup]) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLSharedResource::QOpenGLSharedResource(QOpenGLContextGroup
    *group)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglsharedresource.html#QOpenGLSharedResource

    Parameters
    ----------

    group : Optional[QOpenGLContextGroup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpenGLSharedResource::QOpenGLSharedResource(QOpenGLContextGroup
    #      *group)
    self._noteCreation(QOpenGLSharedResource, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QOpenGLSharedResourceC1EP19QOpenGLContextGroup',
        self._addressOf(group),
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

  def free(self) -> None:
    """
    Calls Qt's 'void QOpenGLSharedResource::free()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglsharedresource.html#free
    """
    #  void QOpenGLSharedResource::free()
    self.uglySide.call('ritual_ZN21QOpenGLSharedResource4freeEv')

  @abstract
  def invalidateResource(self) -> None:
    """
    Qt's 'void QOpenGLSharedResource::invalidateResource()', an abstract
    method: a class built on QOpenGLSharedResource writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglsharedresource.html#invalidateResource
    """

  @overload(QOpenGLContext)
  @overload(NoneType)
  @abstract
  def freeResource(self, context: Optional[QOpenGLContext]) -> None:
    """
    Qt's 'void QOpenGLSharedResource::freeResource(QOpenGLContext *context)',
    an abstract method: a class built on QOpenGLSharedResource writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglsharedresource.html#freeResource

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """


#  Qt's 'QList<QOpenGLSharedResource *>': the list of QOpenGLSharedResource,
#  which 'QList[QOpenGLSharedResource]' gives. It is made here, so that there
#  is one as soon as there can be a QOpenGLSharedResource.
QList.createSpecialization(
    QOpenGLSharedResource, 'address',
    make='ritual_list_make_QOpenGLSharedResource_ptr',
    add='ritual_list_add_QOpenGLSharedResource_ptr',
    size='ritual_list_size_QOpenGLSharedResource_ptr',
    at='ritual_list_at_QOpenGLSharedResource_ptr',
    drop='ritual_list_drop_QOpenGLSharedResource_ptr',
)


#  Qt's 'QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *>',
#  which 'QHash[QOpenGLMultiGroupSharedResource, QOpenGLSharedResource]'
#  gives. It is completed here, in the file of the class whose rituals it
#  has.
from . import QOpenGLMultiGroupSharedResource
QHash.createSpecialization(
    QOpenGLMultiGroupSharedResource, QOpenGLSharedResource, 'address',
    keyCrossing='address',
    make='ritual_map_make_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr',
    put='ritual_map_put_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr',
    size='ritual_map_size_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr',
    key='ritual_map_key_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr',
    value='ritual_map_value_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr',
    has='ritual_map_has_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr',
    get='ritual_map_get_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr',
    drop='ritual_map_drop_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr',
)
