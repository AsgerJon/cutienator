"""
QScxmlStaticScxmlServiceFactoryPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlinvokableservice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScxmlStaticScxmlServiceFactoryPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QScxmlExecutableContent, QScxmlInvokableServiceFactoryPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaObject = WAIT['QMetaObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlStaticScxmlServiceFactoryPrivate(QScxmlInvokableServiceFactoryPrivate):
  """
  The cute side of Qt's QScxmlStaticScxmlServiceFactoryPrivate: a plain
  Python object standing in front of one C++
  QScxmlStaticScxmlServiceFactoryPrivate.

  It is built on the cute 'QScxmlInvokableServiceFactoryPrivate', as Qt's
  QScxmlStaticScxmlServiceFactoryPrivate is built on Qt's
  QScxmlInvokableServiceFactoryPrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's QScxmlStaticScxmlServiceFactoryPrivate yet. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QScxmlStaticScxmlServiceFactoryPrivate that Python can read are attributes,
  1 in all: 'metaObject'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QScxmlStaticScxmlServiceFactoryPrivate is created at the first
    use, not by 'QScxmlStaticScxmlServiceFactoryPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScxmlStaticScxmlServiceFactoryPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlStaticScxmlServiceFactoryPrivate'

  #  A C++ QScxmlStaticScxmlServiceFactoryPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScxmlStaticScxmlServiceFactoryPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlStaticScxmlServiceFactoryPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  metaObject = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metaObject.GET
  def _getMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QScxmlStaticScxmlServiceFactoryPrivate::metaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QScxmlStaticScxmlServiceFactoryPrivate::metaObject
    address = self.uglySide.call(
        'ritual_get_38QScxmlStaticScxmlServiceFactoryPrivate10metaObject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metaObject.SET
  def _setMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QScxmlStaticScxmlServiceFactoryPrivate::metaObject'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('metaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QScxmlStaticScxmlServiceFactoryPrivate::metaObject
    self.uglySide.call(
        'ritual_set_38QScxmlStaticScxmlServiceFactoryPrivate10metaObject',
        self._addressOf(value, 'QMetaObject'),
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

  @overload(
      QMetaObject, WAIT['QScxmlExecutableContent.InvokeInfo'], QList[int],
      QList[WAIT['QScxmlExecutableContent.ParameterInfo']],
  )
  @overload(
      NoneType, WAIT['QScxmlExecutableContent.InvokeInfo'], QList[int],
      QList[WAIT['QScxmlExecutableContent.ParameterInfo']],
  )
  def __init__(
      self,
      metaObject: Optional[QMetaObject],
      invokeInfo: QScxmlExecutableContent.InvokeInfo,
      names: QList[int],
      parameters: QList[QScxmlExecutableContent.ParameterInfo],
  ) -> None:
    """
    Notes what was given, for Qt's 'QScxmlStaticScxmlServiceFactoryPrivate::
    QScxmlStaticScxmlServiceFactoryPrivate(const QMetaObject *metaObject,
    const QScxmlExecutableContent::InvokeInfo &invokeInfo, const
    QList<QScxmlExecutableContent::StringId> &names, const
    QList<QScxmlExecutableContent::ParameterInfo> &parameters)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlstaticscxmlservicefactoryprivate.html

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    invokeInfo : QScxmlExecutableContent.InvokeInfo
      Passed on as a value: Qt reads the C++
      QScxmlExecutableContent::InvokeInfo, which stays Python's own.

    names : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    parameters : QList[QScxmlExecutableContent.ParameterInfo]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QScxmlStaticScxmlServiceFactoryPrivate::
    #      QScxmlStaticScxmlServiceFactoryPrivate(const QMetaObject
    #      *metaObject, const QScxmlExecutableContent::InvokeInfo
    #      &invokeInfo, const QList<QScxmlExecutableContent::StringId>
    #      &names, const QList<QScxmlExecutableContent::ParameterInfo>
    #      &parameters)
    self._noteCreation(
        QScxmlStaticScxmlServiceFactoryPrivate, lambda: Rituals.callFrom(
            'QtScxml',
            'ritual_ZN38QScxmlStaticScxmlServiceFactoryPrivateC1EPK11QMetaO'
            'bjectRKN23QScxmlExecutableContent10InvokeInfoERK5QListIiERKS7_'
            'INS3_13ParameterInfoEE',
            self._addressOf(metaObject, 'QMetaObject'),
            self._valueOf(invokeInfo), self._valueOf(names),
            self._valueOf(parameters),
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
