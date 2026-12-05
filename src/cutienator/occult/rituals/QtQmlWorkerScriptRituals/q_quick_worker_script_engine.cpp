//  Written by dev_tooling.RitualGenerator from the records of QtQmlWorkerScr
//  ipt/6.12.0/QtQmlWorkerScript/private/qquickworkerscript_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlWorkerScript/6.12.0/QtQmlWorkerScript/private/qtqmlworkerscriptglobal_p.h>
#include <QtQmlWorkerScript/QtQmlWorkerScript>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlWorkerScript/6.12.0/QtQmlWorkerScript/private/qquickworkerscript_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlWorkerScript/private/qtqmlworkerscriptglobal_p.h>
#include <QtQmlWorkerScript/private/qquickworkerscript_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmlexpression_p.h>
#include <QtQml/private/qjsvalue_p.h>
#include <QtQml/private/qqmlscriptblob_p.h>
#include <QtQml/private/qqmlscriptdata_p.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qdebug.h>
#include <QtQml/qjsengine.h>
#include <QtCore/qmutex.h>
#include <QtCore/qwaitcondition.h>
#include <QtCore/qfile.h>
#include <QtCore/qdatetime.h>
#include <QtQml/qqmlinfo.h>
#include <QtQml/qqmlfile.h>
#if QT_CONFIG(qml_network)
#include <QtNetwork/qnetworkaccessmanager.h>
#include <QtQml/qqmlnetworkaccessmanagerfactory.h>
#endif
#include <QtQmlWorkerScript/private/qv4serialize_p.h>
#include <QtQml/private/qv4value_p.h>
#include <QtQml/private/qv4functionobject_p.h>
#include <QtQml/private/qv4script_p.h>
#include <QtQml/private/qv4scopedvalue_p.h>
#include <QtQml/private/qv4jscall_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 39, as local:qquickworkerscript.cpp:WorkerEventType
enum class WorkerEventType
{
    Data = QEvent::User,
    Load,
    Remove,
    Error,
    Ready,
    Destroy = QEvent::User + 100,
};

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 94, as local:qquickworkerscript.cpp:WorkerErrorEvent
class WorkerErrorEvent : public QEvent
{
public:
    WorkerErrorEvent(const QQmlError &error)
        : QEvent(QEvent::Type(WorkerEventType::Error)), m_error(error)
    {}

    QQmlError error() const { return m_error; }

private:
    QQmlError m_error;
};

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 107, as local:qquickworkerscript.cpp:WorkerReadyEvent
class WorkerReadyEvent : public QEvent
{
public:
    WorkerReadyEvent() : QEvent(QEvent::Type(WorkerEventType::Ready)) {}
};

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 113, as local:qquickworkerscript.cpp:WorkerDestroyEvent
class WorkerDestroyEvent : public QEvent
{
public:
    WorkerDestroyEvent() : QEvent(QEvent::Type(WorkerEventType::Destroy)) {}
};

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 119, as local:qquickworkerscript.cpp:WorkerScript
struct WorkerScript
    : public QV4::ExecutionEngine::Deletable
    , public QQmlNotifyingBlob::Callback
#if QT_CONFIG(qml_network)
    , public QQmlNetworkAccessManagerFactory
#endif
{
    WorkerScript(QV4::ExecutionEngine *engine);
    ~WorkerScript() = default;

    QV4::ExecutionEngine *engine = nullptr;
    QQuickWorkerScriptEnginePrivate *p = nullptr;
    QQuickWorkerScript *owner = nullptr;

#if QT_CONFIG(qml_network)
    QNetworkAccessManager *create(QObject *parent) final;
#endif

    void ready(QQmlNotifyingBlob *blob) final;
};

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 142, as local:qquickworkerscript.cpp:QQuickWorkerScriptEnginePrivate
class QQuickWorkerScriptEnginePrivate : public QObject
{
    Q_OBJECT
public:
    QQuickWorkerScriptEnginePrivate(QQmlTypeLoader *typeLoader)
        : m_typeLoader(typeLoader), m_nextId(0)
    {
    }

    QQmlTypeLoader *m_typeLoader = nullptr;

    QMutex m_lock;
    QWaitCondition m_wait;

    // ExecutionEngines are owned by the worker script and created and deleted
    // in the worker thread. QQuickWorkerScript instances, however, belong to
    // the main thread. They are only inserted as place holders when creating
    // the worker script.
    QHash<int, QBiPointer<QV4::ExecutionEngine, QQuickWorkerScript>> workers;

    int m_nextId = 0;

    static QV4::ReturnedValue method_sendMessage(const QV4::FunctionObject *, const QV4::Value *thisObject, const QV4::Value *argv, int argc);
    QV4::ExecutionEngine *workerEngine(int id);

    void reportScriptReady(WorkerScript *);
    void reportScriptException(WorkerScript *, const QQmlError &error);

signals:
    void stopThread();

protected:
    bool event(QEvent *) override;

private:
    void processMessage(int id, const QByteArray &data);
    void processLoad(int id, const QUrl &url);
};

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 298, as local:qquickworkerscript.cpp:QQuickWorkerScriptEnginePrivate::reportScriptReady
inline void QQuickWorkerScriptEnginePrivate::reportScriptReady(WorkerScript *script)
{
    QMutexLocker locker(&script->p->m_lock);
    if (script->owner)
        QCoreApplication::postEvent(script->owner, new WorkerReadyEvent);
}

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 305, as local:qquickworkerscript.cpp:QQuickWorkerScriptEnginePrivate::reportScriptException
inline void QQuickWorkerScriptEnginePrivate::reportScriptException(WorkerScript *script,
                                                                  const QQmlError &error)
{
    QMutexLocker locker(&script->p->m_lock);
    if (script->owner)
        QCoreApplication::postEvent(script->owner, new WorkerErrorEvent(error));
}

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 342, as local:qquickworkerscript.cpp:WorkerScript::WorkerScript
inline WorkerScript::WorkerScript(QV4::ExecutionEngine *engine) : engine(engine)
{
    engine->initQmlGlobalObject();

    QV4::Scope scope(engine);
    QV4::ScopedObject api(scope, engine->newObject());
    QV4::ScopedString sendMessageName(scope, engine->newString(QStringLiteral("sendMessage")));
    QV4::ScopedFunctionObject sendMessage(
                scope, QV4::FunctionObject::createBuiltinFunction(
                    engine, sendMessageName,
                    QQuickWorkerScriptEnginePrivate::method_sendMessage, 1));
    api->put(sendMessageName, sendMessage);
    QV4::ScopedString workerScriptName(scope, engine->newString(QStringLiteral("WorkerScript")));
    engine->globalObject->put(workerScriptName, api);

#if QT_CONFIG(qml_network)
    engine->typeLoader()->setNetworkAccessManagerFactory(this);
#endif // qml_network
}

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 362, as local:qquickworkerscript.cpp:WorkerScript::ready
inline void WorkerScript::ready(QQmlNotifyingBlob *scriptBlob)
{
    if (scriptBlob->isComplete()) {
        const auto cu = engine->executableCompilationUnit(
                static_cast<QQmlScriptBlob *>(scriptBlob)->scriptData()->compilationUnit());
        if (cu->isESModule()) {
            if (cu->instantiate())
                cu->evaluate();
        } else {
            QV4::Function *vmFunction = cu->rootFunction();
            QScopedValueRollback<QV4::Function *> savedGlobal(engine->globalCode, vmFunction);
            vmFunction->call(engine->globalObject, nullptr, 0, engine->rootContext());
        }

        if (engine->hasException)
            p->reportScriptException(this, engine->catchExceptionAsQmlError());

    } else {
        Q_ASSERT(scriptBlob->isError());

        const QList<QQmlError> errors = scriptBlob->errors();
        for (const QQmlError &error : errors) {
            // Funnel this through SyntaxError to get the right output format.
            engine->throwSyntaxError(
                    error.description(), error.url().toString(), error.line(), error.column());
            p->reportScriptException(this, engine->catchExceptionAsQmlError());
        }
    }

    p->reportScriptReady(this);
}

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 395, as local:qquickworkerscript.cpp:WorkerScript::create
#if QT_CONFIG(qml_network)
inline QNetworkAccessManager *WorkerScript::create(QObject *parent)
{
    return p->m_typeLoader->createNetworkAccessManager(parent);
}
#endif  // QT_CONFIG(qml_network)

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 438, as _ZN24QQuickWorkerScriptEngine3runEv
inline void QQuickWorkerScriptEngine::run()
{
    {
        QMutexLocker locker(&d->m_lock);
        d->m_wait.wakeAll();
    }

    exec();

    QMutexLocker locker(&d->m_lock);
    for (auto it = d->workers.begin(), end = d->workers.end(); it != end; ++it) {
        if (it->isT1())
            delete it->asT1();
    }

    d->workers.clear();
}

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 324, as _ZN24QQuickWorkerScriptEngineD1Ev
inline QQuickWorkerScriptEngine::~QQuickWorkerScriptEngine()
{
    QCoreApplication::postEvent(d, new WorkerDestroyEvent);

    //We have to force to cleanup the main thread's event queue here
    //to make sure the main GUI release all pending locks/wait conditions which
    //some worker script/agent are waiting for (QQmlListModelWorkerAgent::sync() for example).
    while (!isFinished()) {
        // We can't simply wait here, because the worker thread will not terminate
        // until the main thread processes the last data event it generates
        QCoreApplication::processEvents();
        yieldCurrentThread();
    }

    delete d;
}

//  from ../qtdeclarative/src/qmlworkerscript/qquickworkerscript.cpp, line 401, as _ZN24QQuickWorkerScriptEngine20registerWorkerScriptEP18QQuickWorkerScript
inline int QQuickWorkerScriptEngine::registerWorkerScript(QQuickWorkerScript *owner)
{
    const int id = d->m_nextId++;

    QMutexLocker locker(&d->m_lock);
    d->workers.insert(id, owner);

    return id;
}
//  -----------------------------------------------------------------------

//  A QQuickWorkerScriptEngine that Python can take functions over in. Every QQuickWorkerScriptEngine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickWorkerScriptEngineCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickWorkerScriptEngineCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickWorkerScriptEngineCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWorkerScriptEngineCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWorkerScriptEngineCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWorkerScriptEngineCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWorkerScriptEngineCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWorkerScriptEngineCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickWorkerScriptEngine : public QQuickWorkerScriptEngine {
public:
  using QQuickWorkerScriptEngine::QQuickWorkerScriptEngine;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN7QThread3runEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QQuickWorkerScriptEngine::run()
  void run() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickWorkerScriptEngineCall0 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickWorkerScriptEngine::run();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QThread::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickWorkerScriptEngineCall1 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QThread::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickWorkerScriptEngineCall2 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickWorkerScriptEngineCall3 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickWorkerScriptEngineCall4 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickWorkerScriptEngineCall5 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickWorkerScriptEngineCall6 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickWorkerScriptEngineCall7 call = reinterpret_cast<CuteQQuickWorkerScriptEngineCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickWorkerScriptEngine::metaObject();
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
    return QQuickWorkerScriptEngine::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickWorkerScriptEngine::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QQuickWorkerScriptEngine10metaObjectEv(
    const QQuickWorkerScriptEngine *self) {
  return self->metaObject();
}

//  void *QQuickWorkerScriptEngine::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QQuickWorkerScriptEngine11qt_metacastEPKc(
    QQuickWorkerScriptEngine *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickWorkerScriptEngine::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QQuickWorkerScriptEngine11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickWorkerScriptEngine *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void QQuickWorkerScriptEngine::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickWorkerScriptEngine3runEv(
    QQuickWorkerScriptEngine *self) {
  self->run();
}

//  a Python function taken by a CuteQQuickWorkerScriptEngine, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickWorkerScriptEngine(
    QQuickWorkerScriptEngine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickWorkerScriptEngine *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickWorkerScriptEngine, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickWorkerScriptEngine() {
  return &QQuickWorkerScriptEngine::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickWorkerScriptEnginePrivate *
//      QQuickWorkerScriptEngine::d
extern "C" Q_DECL_EXPORT
QQuickWorkerScriptEnginePrivate *ritual_get_24QQuickWorkerScriptEngine1d(
    QQuickWorkerScriptEngine *self) {
  return self->d;
}

//  writes the data member QQuickWorkerScriptEnginePrivate *
//      QQuickWorkerScriptEngine::d
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickWorkerScriptEngine1d(
    QQuickWorkerScriptEngine *self,
    QQuickWorkerScriptEnginePrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickWorkerScriptEngine::~QQuickWorkerScriptEngine()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickWorkerScriptEngineD1Ev(
    QQuickWorkerScriptEngine *self) {
  delete self;
}

//  int QQuickWorkerScriptEngine::registerWorkerScript(QQuickWorkerScript
//      *a0)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QQuickWorkerScriptEngine20registerWorkerScriptEP18QQuickWorkerScript(
    QQuickWorkerScriptEngine *self,
    QQuickWorkerScript *a0) {
  return self->registerWorkerScript(a0);
}
