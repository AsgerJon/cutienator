"""
QWaylandObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandcompositorextension.h, Qt 6.12.0. Changes made
#  here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaObject, QObjectPrivate
  from . import QWaylandCompositorExtension
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QObjectPrivate = WAIT['QObjectPrivate']
  QWaylandCompositorExtension = WAIT['QWaylandCompositorExtension']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandObject(QObject):
  """
  The cute side of Qt's QWaylandObject: a plain Python object standing in
  front of one C++ QWaylandObject.

  It is built on the cute 'QObject', as Qt's QWaylandObject is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandObject that has a ritual and that Python can
  call so far, 6 names in all: 'metaObject', 'tr', 'extension', 'extensions',
  'addExtension', 'removeExtension'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QWaylandObject that Python can
  read are attributes, 1 in all: 'extension_vector'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandObject::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QWaylandObject::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QWaylandObject::~QWaylandObject()': the destructor: Python never
    removes a C++ QWaylandObject.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QWaylandObject is created at the first use, not by
    'QWaylandObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandObject.
  - Qt tells when it has removed the C++ QWaylandObject. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QWaylandObject::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandobject.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWaylandObject::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN14QWaylandObject2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandObject'

  #  What C++ makes a QWaylandObject of, unasked, where a QWaylandObject is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QWaylandObject is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject', 'QObjectPrivate',)

  #  A C++ QWaylandObject Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandObject'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWaylandObject, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  extension_vector = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @extension_vector.GET
  def _getExtension_vector(self) -> QList[QWaylandCompositorExtension]:
    """
    Reads Qt's data member 'QList<QWaylandCompositorExtension *>
    QWaylandObject::extension_vector' in place: what it gives stands for the
    member itself, and a change made through it changes this QWaylandObject.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QWaylandCompositorExtension *>
    #      QWaylandObject::extension_vector
    address = self.uglySide.call(
        'ritual_get_14QWaylandObject16extension_vector',
    )
    from . import QWaylandCompositorExtension
    return QList[QWaylandCompositorExtension]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWaylandObject::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandobject.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandObject::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QWaylandObject10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def extensions(self) -> QList[QWaylandCompositorExtension]:
    """
    Calls Qt's 'QList<QWaylandCompositorExtension *>
    QWaylandObject::extensions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandobject.html#extensions

    Returns
    -------

    QList[QWaylandCompositorExtension]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QWaylandCompositorExtension *> QWaylandObject::extensions()
    #      const
    address = self.uglySide.call('ritual_ZNK14QWaylandObject10extensionsEv')
    from . import QWaylandCompositorExtension
    return QList[QWaylandCompositorExtension]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @extension_vector.SET
  def _setExtension_vector(
      self,
      value: QList[QWaylandCompositorExtension],
  ) -> None:
    """
    Writes Qt's data member 'QList<QWaylandCompositorExtension *>
    QWaylandObject::extension_vector'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QWaylandCompositorExtension
    if isinstance(value, (list, tuple)):
      value = QList[QWaylandCompositorExtension](value)
    if not isinstance(value, QList[QWaylandCompositorExtension]):
      raise TypeException(
          'extension_vector', value, QList[QWaylandCompositorExtension])
    #  writes the data member QList<QWaylandCompositorExtension *>
    #      QWaylandObject::extension_vector
    self.uglySide.call(
        'ritual_set_14QWaylandObject16extension_vector',
        self._valueOf(value),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QWaylandObject::QWaylandObject(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandobject.html#QWaylandObject

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWaylandObject::QWaylandObject(QObject *parent)
    self._noteCreation(QWaylandObject, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN14QWaylandObjectC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QObjectPrivate)
  @overload(QObjectPrivate, QObject)
  @overload(QObjectPrivate, NoneType)
  def __init__(
      self,
      d: QObjectPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QWaylandObject::QWaylandObject(QObjectPrivate &d, QObject *parent)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandobject.html#QWaylandObject

    Parameters
    ----------

    d : QObjectPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWaylandObject::QWaylandObject(QObjectPrivate &d, QObject *parent)
    self._noteCreation(QWaylandObject, lambda: Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN14QWaylandObjectC1ER14QObjectPrivateP7QObject',
        self._addressOf(d, 'QObjectPrivate'), self._addressOf(parent,
        'QObject'),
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

  @overload(QByteArray)
  def extension(
      self,
      name: QByteArray,
  ) -> Optional[QWaylandCompositorExtension]:
    """
    Calls Qt's 'QWaylandCompositorExtension *QWaylandObject::extension(const
    QByteArray &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandobject.html#extension

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QWaylandCompositorExtension]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandCompositorExtension *QWaylandObject::extension(const
    #      QByteArray &name)
    address = self.uglySide.call(
        'ritual_ZN14QWaylandObject9extensionERK10QByteArray',
        self._valueOf(name),
    )
    from . import QWaylandCompositorExtension
    return QWaylandCompositorExtension._cuteAt(address)

  @overload(int)
  @overload(NoneType)
  def extension(
      self,
      interface: Optional[int],
  ) -> Optional[QWaylandCompositorExtension]:
    """
    Calls Qt's 'QWaylandCompositorExtension *QWaylandObject::extension(const
    wl_interface *interface)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandobject.html#extension

    Parameters
    ----------

    interface : Optional[int]
      The address of a 'wl_interface', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    Optional[QWaylandCompositorExtension]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandCompositorExtension *QWaylandObject::extension(const
    #      wl_interface *interface)
    address = self.uglySide.call(
        'ritual_ZN14QWaylandObject9extensionEPK12wl_interface', interface,
    )
    from . import QWaylandCompositorExtension
    return QWaylandCompositorExtension._cuteAt(address)

  @overload(QWaylandCompositorExtension)
  @overload(NoneType)
  def addExtension(
      self,
      extension: Optional[QWaylandCompositorExtension],
  ) -> None:
    """
    Calls Qt's 'void QWaylandObject::addExtension(QWaylandCompositorExtension
    *extension)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandobject.html#addExtension

    Parameters
    ----------

    extension : Optional[QWaylandCompositorExtension]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandObject::addExtension(QWaylandCompositorExtension
    #      *extension)
    self.uglySide.call(
        'ritual_ZN14QWaylandObject12addExtensionEP27QWaylandCompositorExten'
        'sion',
        self._addressOf(extension),
    )

  @overload(QWaylandCompositorExtension)
  @overload(NoneType)
  def removeExtension(
      self,
      extension: Optional[QWaylandCompositorExtension],
  ) -> None:
    """
    Calls Qt's 'void
    QWaylandObject::removeExtension(QWaylandCompositorExtension *extension)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandobject.html#removeExtension

    Parameters
    ----------

    extension : Optional[QWaylandCompositorExtension]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandObject::removeExtension(QWaylandCompositorExtension
    #      *extension)
    self.uglySide.call(
        'ritual_ZN14QWaylandObject15removeExtensionEP27QWaylandCompositorEx'
        'tension',
        self._addressOf(extension),
    )
