//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopengltimerquery.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-22 (the ledger's P217): how a QOpenGLTimerQuery
//  is removed, 'cuteLeave' to the end of its Cute++ class, and the ritual of
//  'create'.
//  Summon: -std=c++20
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL) && !QT_CONFIG(opengles2)
#include <QtOpenGL/qopengltimerquery.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qpointer.h>
#include <QtCore/qthread.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/qoffscreensurface.h>
#include <QtGui/qopenglcontext.h>
#include <QtCore/qabstracteventdispatcher.h>
#include <QtCore/qcoreapplication.h>
#include <new>
#include <cstring>

//  A QOpenGLTimerQuery that Python can take functions over in. Every QOpenGLTimerQuery
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOpenGLTimerQueryCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOpenGLTimerQueryCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLTimerQueryCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLTimerQueryCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLTimerQueryCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLTimerQueryCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLTimerQueryCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQOpenGLTimerQuery : public QOpenGLTimerQuery {
public:
  using QOpenGLTimerQuery::QOpenGLTimerQuery;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQOpenGLTimerQueryCall0 cuteCall = reinterpret_cast<CuteQOpenGLTimerQueryCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQOpenGLTimerQueryCall1 cuteCall = reinterpret_cast<CuteQOpenGLTimerQueryCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQOpenGLTimerQueryCall2 cuteCall = reinterpret_cast<CuteQOpenGLTimerQueryCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQOpenGLTimerQueryCall3 cuteCall = reinterpret_cast<CuteQOpenGLTimerQueryCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQOpenGLTimerQueryCall4 cuteCall = reinterpret_cast<CuteQOpenGLTimerQueryCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQOpenGLTimerQueryCall5 cuteCall = reinterpret_cast<CuteQOpenGLTimerQueryCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQOpenGLTimerQueryCall6 cuteCall = reinterpret_cast<CuteQOpenGLTimerQueryCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QOpenGLTimerQuery::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QOpenGLTimerQuery::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }

  //  By hand on 2026-12-22 (the ledger's P217), from here to 'private'. Has
  //  OpenGL remove the query in the context it was made in, which is
  //  made current for that where it is not, as Qt's QOpenGLVertexArrayObject
  //  does it: on a QOffscreenSurface, whose format fits. That can be done in
  //  the main thread alone, and in that of the context: elsewhere OpenGL
  //  removes it with the context.
  void cuteLeave() {
    QOpenGLContext *context = cuteContext;
    cuteContext = nullptr;
    disconnect(cuteContextEnds);
    if (!context || !isCreated())
      return;
    QOpenGLContext *before = QOpenGLContext::currentContext();
    if (before == context) {
      destroy();
      return;
    }
    QThread *here = QThread::currentThread();
    if (context->thread() != here || !qGuiApp || qGuiApp->thread() != here)
      return;
    QSurface *surface = before ? before->surface() : nullptr;
    QOffscreenSurface offscreen;
    offscreen.setFormat(context->format());
    offscreen.create();
    if (context->makeCurrent(&offscreen)) {
      destroy();
      context->doneCurrent();
    }
    if (before && surface && surface->surfaceHandle())
      before->makeCurrent(surface);
  }

  //  Notes the context it was made in, and leaves it before it goes: Qt
  //  keeps its bare address. 'isCreated' then gives false, where 'cuteLeave'
  //  could make the context current.
  void cuteNoteContext(QOpenGLContext *context) {
    disconnect(cuteContextEnds);
    cuteContext = context;
    cuteContextEnds = connect(
        context, &QOpenGLContext::aboutToBeDestroyed, this,
        [this] { cuteLeave(); }, Qt::DirectConnection);
  }

  //  'create', which notes the context. Only in one of OpenGL, and not of
  //  OpenGL ES, does Qt set its pointer 'core'; see below.
  bool cuteCreate() {
    QOpenGLContext *now = QOpenGLContext::currentContext();
    const bool made = create();
    if (now && !now->isOpenGLES())
      cuteCoreSet = true;
    if (made)
      cuteNoteContext(now);
    return made;
  }

  //  The last child of one whose pointer 'core' Qt never set. Qt's
  //  constructor leaves the pointer as the memory was, and the destructor of
  //  the data behind the object deletes what it points to, which ended the
  //  program each time. '~QObject()' deletes that data as its very last
  //  step, and the children before it: the last of them takes the data from
  //  the object, and it stays, some 300 bytes. What Qt undoes with the data
  //  is undone here, but that the numbers of its running timers stay taken,
  //  and what Qt keeps of its thread. The child is put into the list by
  //  itself, as 'setParent' tells the object of it, and refuses one of
  //  another thread.
  struct CuteKeepData final : public QObject {
    CuteQOpenGLTimerQuery *of;

    explicit CuteKeepData(CuteQOpenGLTimerQuery *object) : of(object) {
      object->d_ptr->children.append(this);
    }

    static void operator delete(CuteKeepData *self,
                                std::destroying_delete_t) {
      CuteQOpenGLTimerQuery *of = self->of;
      self->~CuteKeepData();
      ::operator delete(self);
      if (of->thread() == QThread::currentThread()) {
        if (auto *timers = QAbstractEventDispatcher::instance())
          timers->unregisterTimers(of);
      }
      QCoreApplication::removePostedEvents(of);
      static_cast<void>(of->d_ptr.take());
    }
  };

  //  What C++ runs in the place of the destructor, whoever deletes the
  //  object: its parent, 'deleteLater' or Python ('destroying delete' of
  //  C++20, which this file is compiled by for that). Qt's own destructor
  //  asks the context the query was made in, and the current one, and looks
  //  at neither: it ends the program where no context is current, where the
  //  query was never made and one is, and where its own is gone. So the
  //  query goes as 'cuteLeave' says, and of Qt's destructors '~QObject()'
  //  alone is run, as '~QOpenGLTimerQuery()' has nothing else to do.
  static void operator delete(CuteQOpenGLTimerQuery *self,
                              std::destroying_delete_t) {
    std::memset(self->taken, 0, sizeof(self->taken));
    self->cuteClassMeta = nullptr;
    self->cuteLeave();
    if (!self->cuteCoreSet) {
      //  '~QObject()' would tell the parent once the data is taken.
      self->setParent(nullptr);
      new CuteKeepData(self);
    }
    self->cuteContextEnds.~Connection();
    self->cuteContext.~QPointer();
    self->QObject::~QObject();
    ::operator delete(self);
  }

private:
  QPointer<QOpenGLContext> cuteContext;
  QMetaObject::Connection cuteContextEnds;
  bool cuteCoreSet = false;
};

//  const QMetaObject *QOpenGLTimerQuery::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QOpenGLTimerQuery10metaObjectEv(
    const QOpenGLTimerQuery *self) {
  return self->metaObject();
}

//  void *QOpenGLTimerQuery::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QOpenGLTimerQuery11qt_metacastEPKc(
    QOpenGLTimerQuery *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QOpenGLTimerQuery::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QOpenGLTimerQuery11qt_metacallEN11QMetaObject4CallEiPPv(
    QOpenGLTimerQuery *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QOpenGLTimerQuery::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QOpenGLTimerQuery2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QOpenGLTimerQuery::tr(s, c, n));
}

//  QOpenGLTimerQuery::QOpenGLTimerQuery(QObject *parent)
extern "C" Q_DECL_EXPORT
QOpenGLTimerQuery *ritual_ZN17QOpenGLTimerQueryC1EP7QObject(
    QObject *parent) {
  return new CuteQOpenGLTimerQuery(parent);
}

//  QOpenGLTimerQuery::~QOpenGLTimerQuery()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOpenGLTimerQueryD1Ev(QOpenGLTimerQuery *self) {
  delete self;
}

//  bool QOpenGLTimerQuery::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QOpenGLTimerQuery6createEv(QOpenGLTimerQuery *self) {
  //  By hand on 2026-12-22 (the ledger's P217).
  if (auto *cute = dynamic_cast<CuteQOpenGLTimerQuery *>(self))
    return cute->cuteCreate();
  return self->create();
}

//  void QOpenGLTimerQuery::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOpenGLTimerQuery7destroyEv(QOpenGLTimerQuery *self) {
  self->destroy();
}

//  bool QOpenGLTimerQuery::isCreated() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QOpenGLTimerQuery9isCreatedEv(
    const QOpenGLTimerQuery *self) {
  return self->isCreated();
}

//  GLuint QOpenGLTimerQuery::objectId() const
extern "C" Q_DECL_EXPORT
GLuint ritual_ZNK17QOpenGLTimerQuery8objectIdEv(
    const QOpenGLTimerQuery *self) {
  return self->objectId();
}

//  void QOpenGLTimerQuery::begin()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOpenGLTimerQuery5beginEv(QOpenGLTimerQuery *self) {
  self->begin();
}

//  void QOpenGLTimerQuery::end()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOpenGLTimerQuery3endEv(QOpenGLTimerQuery *self) {
  self->end();
}

//  GLuint64 QOpenGLTimerQuery::waitForTimestamp() const
extern "C" Q_DECL_EXPORT
GLuint64 ritual_ZNK17QOpenGLTimerQuery16waitForTimestampEv(
    const QOpenGLTimerQuery *self) {
  return self->waitForTimestamp();
}

//  void QOpenGLTimerQuery::recordTimestamp()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOpenGLTimerQuery15recordTimestampEv(
    QOpenGLTimerQuery *self) {
  self->recordTimestamp();
}

//  bool QOpenGLTimerQuery::isResultAvailable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QOpenGLTimerQuery17isResultAvailableEv(
    const QOpenGLTimerQuery *self) {
  return self->isResultAvailable();
}

//  GLuint64 QOpenGLTimerQuery::waitForResult() const
extern "C" Q_DECL_EXPORT
GLuint64 ritual_ZNK17QOpenGLTimerQuery13waitForResultEv(
    const QOpenGLTimerQuery *self) {
  return self->waitForResult();
}

//  a Python function taken by a CuteQOpenGLTimerQuery, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpenGLTimerQuery(
    QOpenGLTimerQuery *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpenGLTimerQuery *>(self)->take(key, call);
}

//  the method list moc wrote for QOpenGLTimerQuery, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QOpenGLTimerQuery() {
  return &QOpenGLTimerQuery::staticMetaObject;
}

#endif  // !defined(QT_NO_OPENGL) && !QT_CONFIG(opengles2)
