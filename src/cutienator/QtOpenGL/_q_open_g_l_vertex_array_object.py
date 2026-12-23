"""
QOpenGLVertexArrayObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglvertexarrayobject.h, Qt 6.12.0. Changes made here are
#  lost, save '__init__', written by hand on 2026-12-19, and
#  'Binder.__enter__', 'Binder.__exit__', written by hand on 2026-12-22, and
#  '__ugly_class__', '__doc__', 'Binder.__init__', 'Binder.release',
#  'Binder.rebind', written by hand on 2026-12-22, and
#  'Binder.__ugly_class__', 'Binder.__doc__', written by hand on 2026-12-22,
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import GlUgly, Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLVertexArrayObject(QObject):
  """
  The cute side of Qt's QOpenGLVertexArrayObject: a plain Python object
  standing in front of one C++ QOpenGLVertexArrayObject.

  It is built on the cute 'QObject', as Qt's QOpenGLVertexArrayObject is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGLVertexArrayObject that has a ritual and that
  Python can call so far, 8 names in all: 'metaObject', 'tr', 'create',
  'destroy', 'isCreated', 'objectId', 'bind', 'release'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QOpenGLVertexArrayObject::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QOpenGLVertexArrayObject::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QOpenGLVertexArrayObject::~QOpenGLVertexArrayObject()': the
    destructor: Python never removes a C++ QOpenGLVertexArrayObject.

  What has no ritual
  ------------------

  7 of the 19 functions Qt declares: 5 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QOpenGLVertexArrayObject is created by
    'QOpenGLVertexArrayObject(...)' at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - 'bind' and 'release' of one that was made once raise 'RuntimeError' where
    no QOpenGLContext is current on this thread, or the one it was made in is
    gone, and so do those of a 'Binder' of it. On one that never was made
    they do nothing, as in C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLVertexArrayObject.
  - Qt tells when it has removed the C++ QOpenGLVertexArrayObject. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QOpenGLVertexArrayObject, each a class in
  #  here as in C++.

  class Binder(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLVertexArrayObject::Binder: a plain Python
    object standing in front of one C++ QOpenGLVertexArrayObject::Binder.

    Nothing of Qt takes a QOpenGLVertexArrayObject::Binder over once a
    program made it, so the C++ QOpenGLVertexArrayObject::Binder behind a
    cute one a program made is Python's own: it is removed, by the ritual
    named in '__delete_ritual__', when the cute object goes, and its
    destructor runs then, as it does in C++ at the end of a block. One handed
    to Qt by its address is Python's no more, and is never removed by Python.

    What exists
    -----------

    Every function of Qt's QOpenGLVertexArrayObject::Binder that has a ritual
    and that Python can call so far, 2 names in all: 'release', 'rebind'. It
    can be made from Python, in 1 way; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLVertexArrayObject::Binder::~Binder()': the destructor:
      Python removes its C++ QOpenGLVertexArrayObject::Binder by it, and has
      no other use for it.

    What has no ritual
    ------------------

    2 of the 6 functions Qt declares: 2 forbidden.

    What to expect
    --------------

    - The C++ QOpenGLVertexArrayObject::Binder is created by
      'QOpenGLVertexArrayObject::Binder(...)' at once, as C++ creates it: Qt
      reads what it is handed as it is then.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is refused in the place of the QOpenGLVertexArrayObject, which Qt
      asks at once.
    - Python removes the C++ QOpenGLVertexArrayObject::Binder a program made
      when its cute object goes, unless Qt was handed its address. One Qt
      made and handed out is Qt's, and stays.
    - Its destructor runs 'release' of the QOpenGLVertexArrayObject. Where
      that cannot be, as Qt has removed the object, its context is gone, or
      none is current, the C++ QOpenGLVertexArrayObject::Binder stays, of a
      few bytes, and nothing is released. The end of a 'with' block raises
      'RuntimeError' then, as 'release' does.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QOpenGLVertexArrayObject = WAIT['QOpenGLVertexArrayObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLVertexArrayObject::Binder'

    #  What C++ makes a QOpenGLVertexArrayObject::Binder of, unasked, where a
    #  QOpenGLVertexArrayObject::Binder is taken: the one argument of each
    #  constructor Qt does not declare 'explicit'. A call given one of these
    #  where a QOpenGLVertexArrayObject::Binder is taken makes one of it; see
    #  'CuteSpace'.
    __implicit_from__ = ('QOpenGLVertexArrayObject',)

    #  What stands for its C++ object looks at the QOpenGLVertexArrayObject
    #  before the removal; see 'GlUgly.askBefore'.
    __ugly_class__ = GlUgly

    #  Qt's '~QOpenGLVertexArrayObject::Binder()'. C++ cannot copy the class,
    #  and nothing of Qt takes one over, so Python owns the C++
    #  QOpenGLVertexArrayObject::Binder behind a cute one a program made, and
    #  removes it by this ritual when the cute object goes.
    __delete_ritual__ = 'ritual_ZN24QOpenGLVertexArrayObject6BinderD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __enter__(self) -> Binder:
      """
      Begins a 'with' block: gives this object.
      It bound the vertex array object as it was made.

      Raises
      ------

      RuntimeError
        The block of this object ended before.
      """
      _ = self.uglySide.getAddress()
      return self

    def __exit__(self, error: Any = None, *_: Any) -> None:
      """
      Ends the 'with' block: releases the vertex array object, see 'release',
      and removes the C++ object now, whose destructor does that at the end
      of a block of C++. An exception of the block goes on.

      Raises
      ------

      RuntimeError
        The vertex array object cannot be released: no QOpenGLContext is
        current, its own is gone, or Qt has removed the object. Nothing is
        said of that where an exception of the block goes on.
      """
      try:
        if error is None:
          QOpenGLVertexArrayObject.Binder.release(self)
      finally:
        self.uglySide.removeNow("its 'with' block ended")

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QOpenGLVertexArrayObject)
    def __init__(self, v: QOpenGLVertexArrayObject) -> None:
      """
      Calls Qt's
      'QOpenGLVertexArrayObject::Binder::Binder(QOpenGLVertexArrayObject *v)'
      at once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglvertexarrayobject-binder.html#Binder

      Parameters
      ----------

      v : QOpenGLVertexArrayObject
        Passed on as the address of its C++ object. Qt goes on reading it, so
        the object made holds it for as long as it lives itself; the program
        may let go of it. None is refused: Qt reads through nothing there,
        and C++ ends the program.

      Raises
      ------

      RuntimeError
        'v' was made before, and no QOpenGLContext is current on this thread.
      """
      #  QOpenGLVertexArrayObject::Binder::Binder(QOpenGLVertexArrayObject
      #      *v)
      self._noteCreation(
          QOpenGLVertexArrayObject.Binder, lambda: v.uglySide.callAt(
              self._madeOnAddress(v),
              'ritual_ZN24QOpenGLVertexArrayObject6BinderC1EPS_',
          ))
      self._getUglySide().askBefore(
          v.uglySide, 'ritual_ZN24QOpenGLVertexArrayObject7releaseEv')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def release(self) -> None:
      """
      Calls Qt's 'void QOpenGLVertexArrayObject::Binder::release()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglvertexarrayobject-binder.html#release
      """
      #  void QOpenGLVertexArrayObject::Binder::release(), which is
      #  'release' of the object it binds: that one looks first.
      _ = self.uglySide.getAddress()
      for bound in self.__borrowed_objects__ or ():
        QOpenGLVertexArrayObject.release(bound)

    def rebind(self) -> None:
      """
      Calls Qt's 'void QOpenGLVertexArrayObject::Binder::rebind()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglvertexarrayobject-binder.html#rebind
      """
      #  void QOpenGLVertexArrayObject::Binder::rebind(), which is 'bind' of
      #  the object it binds: that one looks first.
      _ = self.uglySide.getAddress()
      for bound in self.__borrowed_objects__ or ():
        QOpenGLVertexArrayObject.bind(bound)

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
    Calls Qt's 'QString QOpenGLVertexArrayObject::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglvertexarrayobject.html#tr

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
    #  QString QOpenGLVertexArrayObject::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN24QOpenGLVertexArrayObject2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLVertexArrayObject'

  #  What stands for its C++ object looks whether OpenGL can be called
  #  before a function of Qt that does not; see 'GlUgly'.
  __ugly_class__ = GlUgly

  #  A C++ QOpenGLVertexArrayObject Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLVertexArrayObject'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QOpenGLVertexArrayObject::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobject.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QOpenGLVertexArrayObject::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QOpenGLVertexArrayObject10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isCreated(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLVertexArrayObject::isCreated() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobject.html#isCreated
    """
    #  bool QOpenGLVertexArrayObject::isCreated() const
    return self.uglySide.call(
        'ritual_ZNK24QOpenGLVertexArrayObject9isCreatedEv',
    )

  def objectId(self) -> int:
    """
    Calls Qt's 'GLuint QOpenGLVertexArrayObject::objectId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobject.html#objectId
    """
    #  GLuint QOpenGLVertexArrayObject::objectId() const
    return self.uglySide.call(
        'ritual_ZNK24QOpenGLVertexArrayObject8objectIdEv',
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QOpenGLVertexArrayObject::QOpenGLVertexArrayObject(QObject
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobject.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QOpenGLVertexArrayObject::QOpenGLVertexArrayObject(QObject *parent)
    self._noteCreation(QOpenGLVertexArrayObject, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN24QOpenGLVertexArrayObjectC1EP7QObject',
        self._addressOf(parent),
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

  def create(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLVertexArrayObject::create()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobject.html#create
    """
    #  bool QOpenGLVertexArrayObject::create()
    return self.uglySide.call('ritual_ZN24QOpenGLVertexArrayObject6createEv')

  def destroy(self) -> None:
    """
    Calls Qt's 'void QOpenGLVertexArrayObject::destroy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobject.html#destroy
    """
    #  void QOpenGLVertexArrayObject::destroy()
    self.uglySide.call('ritual_ZN24QOpenGLVertexArrayObject7destroyEv')

  def bind(self) -> None:
    """
    Calls Qt's 'void QOpenGLVertexArrayObject::bind()'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglvertexarrayobject.html#bind
    """
    #  void QOpenGLVertexArrayObject::bind()
    self.uglySide.call('ritual_ZN24QOpenGLVertexArrayObject4bindEv')

  def release(self) -> None:
    """
    Calls Qt's 'void QOpenGLVertexArrayObject::release()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglvertexarrayobject.html#release
    """
    #  void QOpenGLVertexArrayObject::release()
    self.uglySide.call('ritual_ZN24QOpenGLVertexArrayObject7releaseEv')
