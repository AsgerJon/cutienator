//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopengltimerquery.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_time_monitor_samples and
//  ritual_cute_time_monitor_intervals. And on 2026-12-22 (the ledger's
//  P217): how a QOpenGLTimeMonitor is removed, and which of its timers have
//  a sample, 'cuteLeave' to the end of its Cute++ class, the rituals of
//  'create', 'recordSample' and 'reset', and the look before the calls,
//  ritual_cute_gl_look_QOpenGLTimeMonitor.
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
#include <new>
#include <utility>
#include <cstring>
#include <QtCore/QList>

//  A QOpenGLTimeMonitor that Python can take functions over in. Every QOpenGLTimeMonitor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOpenGLTimeMonitorCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOpenGLTimeMonitorCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLTimeMonitorCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLTimeMonitorCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLTimeMonitorCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLTimeMonitorCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLTimeMonitorCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQOpenGLTimeMonitor : public QOpenGLTimeMonitor {
public:
  using QOpenGLTimeMonitor::QOpenGLTimeMonitor;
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
      int handled = 0;
      CuteQOpenGLTimeMonitorCall0 call = reinterpret_cast<CuteQOpenGLTimeMonitorCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQOpenGLTimeMonitorCall1 call = reinterpret_cast<CuteQOpenGLTimeMonitorCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQOpenGLTimeMonitorCall2 call = reinterpret_cast<CuteQOpenGLTimeMonitorCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQOpenGLTimeMonitorCall3 call = reinterpret_cast<CuteQOpenGLTimeMonitorCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQOpenGLTimeMonitorCall4 call = reinterpret_cast<CuteQOpenGLTimeMonitorCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQOpenGLTimeMonitorCall5 call = reinterpret_cast<CuteQOpenGLTimeMonitorCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQOpenGLTimeMonitorCall6 call = reinterpret_cast<CuteQOpenGLTimeMonitorCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : QOpenGLTimeMonitor::metaObject();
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
    return QOpenGLTimeMonitor::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }

  //  By hand on 2026-12-22 (the ledger's P217), from here to 'private'. Has
  //  OpenGL remove the timers in the context they were made in, which is
  //  made current for that where it is not, as Qt's QOpenGLVertexArrayObject
  //  does it: on a QOffscreenSurface, whose format fits. That can be done in
  //  the main thread alone, and in that of the context: elsewhere OpenGL
  //  removes them with the context.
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

  //  Notes the context they were made in, and leaves it before it goes: Qt
  //  keeps its bare address. 'isCreated' then gives false, where 'cuteLeave'
  //  could make the context current.
  void cuteNoteContext(QOpenGLContext *context) {
    disconnect(cuteContextEnds);
    cuteContext = context;
    cuteContextEnds = connect(
        context, &QOpenGLContext::aboutToBeDestroyed, this,
        [this] { cuteLeave(); }, Qt::DirectConnection);
  }

  //  'create', which notes the context. New timers have no samples: Qt keeps
  //  the place of the last one, and would go on from there, past them.
  bool cuteCreate() {
    if (isCreated() && objectIds().size() == sampleCount())
      return create();
    QOpenGLContext *now = QOpenGLContext::currentContext();
    if (!create())
      return false;
    cuteNoteContext(now);
    cuteReset();
    //  Whether Qt measures by 'GL_EXT_timer_query', as its 'create' asks.
    cuteByElapsed =
        now->format().version() <= std::pair(3, 2)
        && !now->hasExtension(QByteArrayLiteral("GL_ARB_timer_query"))
        && now->hasExtension(QByteArrayLiteral("GL_EXT_timer_query"));
    return true;
  }

  int cuteRecordSample() { return cuteSample = recordSample(); }

  void cuteReset() {
    reset();
    cuteSample = -1;
  }

  //  32 where every timer has its sample, and Qt would read past them for
  //  the next one; not where it measures by 'GL_EXT_timer_query', which ends
  //  the last measurement then. 64 where none has, and Qt would read before
  //  them for the last one.
  int cuteLookAtSample() const {
    if (cuteSample < 0)
      return 64;
    return cuteByElapsed || cuteSample + 1 < objectIds().size() ? 0 : 32;
  }

  //  What C++ runs in the place of the destructor, whoever deletes the
  //  object: its parent, 'deleteLater' or Python ('destroying delete' of
  //  C++20, which this file is compiled by for that). Qt's own destructor
  //  asks the context the timers were made in, and the current one, and
  //  looks at neither: it ends the program where no context is current,
  //  where there are no timers and one is, and where their own is gone. So
  //  the timers go as 'cuteLeave' says, and of Qt's destructors '~QObject()'
  //  alone is run, as '~QOpenGLTimeMonitor()' has nothing else to do.
  static void operator delete(CuteQOpenGLTimeMonitor *self,
                              std::destroying_delete_t) {
    std::memset(self->taken, 0, sizeof(self->taken));
    self->cuteClassMeta = nullptr;
    self->cuteLeave();
    self->cuteContextEnds.~Connection();
    self->cuteContext.~QPointer();
    self->QObject::~QObject();
    ::operator delete(self);
  }

private:
  QPointer<QOpenGLContext> cuteContext;
  QMetaObject::Connection cuteContextEnds;
  int cuteSample = -1;
  bool cuteByElapsed = false;
};

//  const QMetaObject *QOpenGLTimeMonitor::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QOpenGLTimeMonitor10metaObjectEv(
    const QOpenGLTimeMonitor *self) {
  return self->metaObject();
}

//  void *QOpenGLTimeMonitor::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QOpenGLTimeMonitor11qt_metacastEPKc(
    QOpenGLTimeMonitor *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QOpenGLTimeMonitor::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QOpenGLTimeMonitor11qt_metacallEN11QMetaObject4CallEiPPv(
    QOpenGLTimeMonitor *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QOpenGLTimeMonitor::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QOpenGLTimeMonitor2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QOpenGLTimeMonitor::tr(s, c, n));
}

//  QOpenGLTimeMonitor::QOpenGLTimeMonitor(QObject *parent)
extern "C" Q_DECL_EXPORT
QOpenGLTimeMonitor *ritual_ZN18QOpenGLTimeMonitorC1EP7QObject(
    QObject *parent) {
  return new CuteQOpenGLTimeMonitor(parent);
}

//  QOpenGLTimeMonitor::~QOpenGLTimeMonitor()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLTimeMonitorD1Ev(QOpenGLTimeMonitor *self) {
  delete self;
}

//  void QOpenGLTimeMonitor::setSampleCount(int sampleCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLTimeMonitor14setSampleCountEi(
    QOpenGLTimeMonitor *self,
    int sampleCount) {
  self->setSampleCount(sampleCount);
}

//  int QOpenGLTimeMonitor::sampleCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QOpenGLTimeMonitor11sampleCountEv(
    const QOpenGLTimeMonitor *self) {
  return self->sampleCount();
}

//  bool QOpenGLTimeMonitor::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QOpenGLTimeMonitor6createEv(QOpenGLTimeMonitor *self) {
  //  By hand on 2026-12-22 (the ledger's P217).
  if (auto *cute = dynamic_cast<CuteQOpenGLTimeMonitor *>(self))
    return cute->cuteCreate();
  return self->create();
}

//  void QOpenGLTimeMonitor::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLTimeMonitor7destroyEv(QOpenGLTimeMonitor *self) {
  self->destroy();
}

//  bool QOpenGLTimeMonitor::isCreated() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QOpenGLTimeMonitor9isCreatedEv(
    const QOpenGLTimeMonitor *self) {
  return self->isCreated();
}

//  QList<GLuint> QOpenGLTimeMonitor::objectIds() const
extern "C" Q_DECL_EXPORT
QList<GLuint> *ritual_ZNK18QOpenGLTimeMonitor9objectIdsEv(
    const QOpenGLTimeMonitor *self) {
  return new QList<GLuint>(self->objectIds());
}

//  int QOpenGLTimeMonitor::recordSample()
extern "C" Q_DECL_EXPORT
int ritual_ZN18QOpenGLTimeMonitor12recordSampleEv(QOpenGLTimeMonitor *self) {
  //  By hand on 2026-12-22 (the ledger's P217).
  if (auto *cute = dynamic_cast<CuteQOpenGLTimeMonitor *>(self))
    return cute->cuteRecordSample();
  return self->recordSample();
}

//  bool QOpenGLTimeMonitor::isResultAvailable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QOpenGLTimeMonitor17isResultAvailableEv(
    const QOpenGLTimeMonitor *self) {
  return self->isResultAvailable();
}

//  QList<GLuint64> QOpenGLTimeMonitor::waitForSamples() const
extern "C" Q_DECL_EXPORT
QList<GLuint64> *ritual_ZNK18QOpenGLTimeMonitor14waitForSamplesEv(
    const QOpenGLTimeMonitor *self) {
  return new QList<GLuint64>(self->waitForSamples());
}

//  QList<GLuint64> QOpenGLTimeMonitor::waitForIntervals() const
extern "C" Q_DECL_EXPORT
QList<GLuint64> *ritual_ZNK18QOpenGLTimeMonitor16waitForIntervalsEv(
    const QOpenGLTimeMonitor *self) {
  return new QList<GLuint64>(self->waitForIntervals());
}

//  void QOpenGLTimeMonitor::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QOpenGLTimeMonitor5resetEv(QOpenGLTimeMonitor *self) {
  //  By hand on 2026-12-22 (the ledger's P217).
  if (auto *cute = dynamic_cast<CuteQOpenGLTimeMonitor *>(self))
    cute->cuteReset();
  else
    self->reset();
}



//  a Python function taken by a CuteQOpenGLTimeMonitor, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpenGLTimeMonitor(
    QOpenGLTimeMonitor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpenGLTimeMonitor *>(self)->take(key, call);
}

//  the method list moc wrote for QOpenGLTimeMonitor, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QOpenGLTimeMonitor() {
  return &QOpenGLTimeMonitor::staticMetaObject;
}

//  a QList<GLuint> a ritual of QOpenGLTimeMonitor gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QOpenGLTimeMonitor__QList_GLuint(QList<GLuint> *self) {
  delete self;
}

//  a QList<GLuint64> a ritual of QOpenGLTimeMonitor gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QOpenGLTimeMonitor__QList_GLuint64(QList<GLuint64> *self) {
  delete self;
}

//  QList<GLuint64> QOpenGLTimeMonitor::waitForSamples() const, written by
//  hand on 2026-12-06. GLuint64 is uint64_t, which is 'unsigned long' on
//  Linux and 'unsigned long long' on macOS and Windows, so QList<GLuint64>
//  is on Linux another class than the QList<quint64> whose rituals the cute
//  QList['quint64'] has. The numbers Qt gives are copied into a new
//  QList<quint64>, which Python owns and removes by that list's own drop
//  ritual.
extern "C" Q_DECL_EXPORT
QList<quint64> *ritual_cute_time_monitor_samples(
    const QOpenGLTimeMonitor *self) {
  const QList<GLuint64> samples = self->waitForSamples();
  QList<quint64> *copied = new QList<quint64>();
  copied->reserve(samples.size());
  for (const GLuint64 sample : samples)
    copied->append(quint64(sample));
  return copied;
}

//  QList<GLuint64> QOpenGLTimeMonitor::waitForIntervals() const, written by
//  hand on 2026-12-06, as ritual_cute_time_monitor_samples, for the same
//  reason: the numbers are copied into a new QList<quint64>.
extern "C" Q_DECL_EXPORT
QList<quint64> *ritual_cute_time_monitor_intervals(
    const QOpenGLTimeMonitor *self) {
  const QList<GLuint64> intervals = self->waitForIntervals();
  QList<quint64> *copied = new QList<quint64>();
  copied->reserve(intervals.size());
  for (const GLuint64 interval : intervals)
    copied->append(quint64(interval));
  return copied;
}

//  Whether 'recordSample' and 'isResultAvailable' can call OpenGL, by hand
//  on 2026-12-22 (the ledger's P217): see cute_gl_looks.cpp, where those of
//  the other classes are, for 1, 2 and 3, and 'cuteLookAtSample' for 32 and
//  64.
extern "C" Q_DECL_EXPORT
int ritual_cute_gl_look_QOpenGLTimeMonitor(
    const QOpenGLTimeMonitor *self,
    const QPointer<QObject> *) {
  const int answer = (self && self->isCreated() ? 0 : 1)
      | (QOpenGLContext::currentContext() ? 0 : 2);
  const auto *cute = dynamic_cast<const CuteQOpenGLTimeMonitor *>(self);
  return answer || !cute ? answer : cute->cuteLookAtSample();
}

#endif  // !defined(QT_NO_OPENGL) && !QT_CONFIG(opengles2)
