//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenemanager_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/6.12.0/QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenemanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuick3DWindowAttachment that Python can take functions over in. Every QQuick3DWindowAttachment
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DWindowAttachmentCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DWindowAttachmentCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DWindowAttachmentCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DWindowAttachmentCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DWindowAttachmentCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DWindowAttachmentCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DWindowAttachmentCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DWindowAttachment : public QQuick3DWindowAttachment {
public:
  using QQuick3DWindowAttachment::QQuick3DWindowAttachment;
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
      CuteQQuick3DWindowAttachmentCall0 call = reinterpret_cast<CuteQQuick3DWindowAttachmentCall0>(taken[0]);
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
      CuteQQuick3DWindowAttachmentCall1 call = reinterpret_cast<CuteQQuick3DWindowAttachmentCall1>(taken[1]);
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
      CuteQQuick3DWindowAttachmentCall2 call = reinterpret_cast<CuteQQuick3DWindowAttachmentCall2>(taken[2]);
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
      CuteQQuick3DWindowAttachmentCall3 call = reinterpret_cast<CuteQQuick3DWindowAttachmentCall3>(taken[3]);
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
      CuteQQuick3DWindowAttachmentCall4 call = reinterpret_cast<CuteQQuick3DWindowAttachmentCall4>(taken[4]);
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
      CuteQQuick3DWindowAttachmentCall5 call = reinterpret_cast<CuteQQuick3DWindowAttachmentCall5>(taken[5]);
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
      CuteQQuick3DWindowAttachmentCall6 call = reinterpret_cast<CuteQQuick3DWindowAttachmentCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQuick3DWindowAttachment::metaObject();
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
    return QQuick3DWindowAttachment::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DWindowAttachment::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QQuick3DWindowAttachment10metaObjectEv(
    const QQuick3DWindowAttachment *self) {
  return self->metaObject();
}

//  void *QQuick3DWindowAttachment::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QQuick3DWindowAttachment11qt_metacastEPKc(
    QQuick3DWindowAttachment *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DWindowAttachment::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QQuick3DWindowAttachment11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DWindowAttachment *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DWindowAttachment::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QQuick3DWindowAttachment2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DWindowAttachment::tr(s, c, n));
}

//  QQuick3DWindowAttachment::QQuick3DWindowAttachment(QQuickWindow *window)
extern "C" Q_DECL_EXPORT
QQuick3DWindowAttachment *ritual_ZN24QQuick3DWindowAttachmentC1EP12QQuickWindow(
    QQuickWindow *window) {
  return new CuteQQuick3DWindowAttachment(window);
}

//  QQuick3DWindowAttachment::~QQuick3DWindowAttachment()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachmentD1Ev(
    QQuick3DWindowAttachment *self) {
  delete self;
}

//  void QQuick3DWindowAttachment::preSync()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment7preSyncEv(
    QQuick3DWindowAttachment *self) {
  self->preSync();
}

//  void QQuick3DWindowAttachment::cleanupResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment16cleanupResourcesEv(
    QQuick3DWindowAttachment *self) {
  self->cleanupResources();
}

//  SyncResult
//      QQuick3DWindowAttachment::synchronize(QSet<QSSGRenderGraphObject *>
//      &resourceLoaders)
extern "C" Q_DECL_EXPORT
QQuick3DWindowAttachment::SyncResult ritual_ZN24QQuick3DWindowAttachment11synchronizeER4QSetIP21QSSGRenderGraphObjectE(
    QQuick3DWindowAttachment *self,
    QSet<QSSGRenderGraphObject *> *resourceLoaders) {
  return self->synchronize(*resourceLoaders);
}

//  void QQuick3DWindowAttachment::requestUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment13requestUpdateEv(
    QQuick3DWindowAttachment *self) {
  self->requestUpdate();
}

//  void QQuick3DWindowAttachment::evaluateEol()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment11evaluateEolEv(
    QQuick3DWindowAttachment *self) {
  self->evaluateEol();
}

//  QQuickWindow *QQuick3DWindowAttachment::window() const
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_ZNK24QQuick3DWindowAttachment6windowEv(
    const QQuick3DWindowAttachment *self) {
  return self->window();
}

//  QSSGRenderRoot *QQuick3DWindowAttachment::rootNode() const
extern "C" Q_DECL_EXPORT
QSSGRenderRoot *ritual_ZNK24QQuick3DWindowAttachment8rootNodeEv(
    const QQuick3DWindowAttachment *self) {
  return self->rootNode();
}

//  const std::shared_ptr<QSSGRenderContextInterface>
//      &QQuick3DWindowAttachment::rci() const
extern "C" Q_DECL_EXPORT
const std::shared_ptr<QSSGRenderContextInterface> *ritual_ZNK24QQuick3DWindowAttachment3rciEv(
    const QQuick3DWindowAttachment *self) {
  return &(self->rci());
}

//  void QQuick3DWindowAttachment::setRci(const
//      std::shared_ptr<QSSGRenderContextInterface> &rciptr)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment6setRciERKSt10shared_ptrI26QSSGRenderContextInterfaceE(
    QQuick3DWindowAttachment *self,
    const std::shared_ptr<QSSGRenderContextInterface> *rciptr) {
  self->setRci(*rciptr);
}

//  void QQuick3DWindowAttachment::registerSceneManager(QQuick3DSceneManager
//      &manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment20registerSceneManagerER20QQuick3DSceneManager(
    QQuick3DWindowAttachment *self,
    QQuick3DSceneManager *manager) {
  self->registerSceneManager(*manager);
}

//  void
//      QQuick3DWindowAttachment::unregisterSceneManager(QQuick3DSceneManager
//      &manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment22unregisterSceneManagerER20QQuick3DSceneManager(
    QQuick3DWindowAttachment *self,
    QQuick3DSceneManager *manager) {
  self->unregisterSceneManager(*manager);
}

//  void QQuick3DWindowAttachment::queueForCleanup(QSSGRenderGraphObject
//      *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment15queueForCleanupEP21QSSGRenderGraphObject(
    QQuick3DWindowAttachment *self,
    QSSGRenderGraphObject *obj) {
  self->queueForCleanup(obj);
}

//  void QQuick3DWindowAttachment::queueForCleanup(QQuick3DSceneManager
//      *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment15queueForCleanupEP20QQuick3DSceneManager(
    QQuick3DWindowAttachment *self,
    QQuick3DSceneManager *manager) {
  self->queueForCleanup(manager);
}

//  void QQuick3DWindowAttachment::queueForCleanup(QSSGRenderLayer *layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment15queueForCleanupEP15QSSGRenderLayer(
    QQuick3DWindowAttachment *self,
    QSSGRenderLayer *layer) {
  self->queueForCleanup(layer);
}

//  void QQuick3DWindowAttachment::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment22releaseCachedResourcesEv(
    QQuick3DWindowAttachment *self) {
  self->releaseCachedResources();
}

//  void QQuick3DWindowAttachment::renderContextInterfaceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment29renderContextInterfaceChangedEv(
    QQuick3DWindowAttachment *self) {
  self->renderContextInterfaceChanged();
}

//  void QQuick3DWindowAttachment::onReleaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment24onReleaseCachedResourcesEv(
    QQuick3DWindowAttachment *self) {
  self->onReleaseCachedResources();
}

//  void QQuick3DWindowAttachment::onInvalidated()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DWindowAttachment13onInvalidatedEv(
    QQuick3DWindowAttachment *self) {
  self->onInvalidated();
}

//  a Python function taken by a CuteQQuick3DWindowAttachment, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DWindowAttachment(
    QQuick3DWindowAttachment *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DWindowAttachment *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DWindowAttachment, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DWindowAttachment() {
  return &QQuick3DWindowAttachment::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrendergraphobject.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderlayer_p.h>
#include <QtCore/qlist.h>

//  reads the data member QSSGRenderRoot *
//      QQuick3DWindowAttachment::m_rootNode
extern "C" Q_DECL_EXPORT
QSSGRenderRoot *ritual_get_24QQuick3DWindowAttachment10m_rootNode(
    QQuick3DWindowAttachment *self) {
  return self->m_rootNode;
}

//  writes the data member QSSGRenderRoot *
//      QQuick3DWindowAttachment::m_rootNode
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DWindowAttachment10m_rootNode(
    QQuick3DWindowAttachment *self,
    QSSGRenderRoot *value) {
  self->m_rootNode = value;
}

//  reads the data member QList<QQuick3DSceneManager *>
//      QQuick3DWindowAttachment::sceneManagers
extern "C" Q_DECL_EXPORT
QList<QQuick3DSceneManager *> *ritual_get_24QQuick3DWindowAttachment13sceneManagers(
    QQuick3DWindowAttachment *self) {
  return &self->sceneManagers;
}

//  writes the data member QList<QQuick3DSceneManager *>
//      QQuick3DWindowAttachment::sceneManagers
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DWindowAttachment13sceneManagers(
    QQuick3DWindowAttachment *self,
    const QList<QQuick3DSceneManager *> *value) {
  self->sceneManagers = *value;
}

//  reads the data member QList<QQuick3DSceneManager *>
//      QQuick3DWindowAttachment::sceneManagerCleanupQueue
extern "C" Q_DECL_EXPORT
QList<QQuick3DSceneManager *> *ritual_get_24QQuick3DWindowAttachment24sceneManagerCleanupQueue(
    QQuick3DWindowAttachment *self) {
  return &self->sceneManagerCleanupQueue;
}

//  writes the data member QList<QQuick3DSceneManager *>
//      QQuick3DWindowAttachment::sceneManagerCleanupQueue
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DWindowAttachment24sceneManagerCleanupQueue(
    QQuick3DWindowAttachment *self,
    const QList<QQuick3DSceneManager *> *value) {
  self->sceneManagerCleanupQueue = *value;
}

//  reads the data member QList<QSSGRenderGraphObject *>
//      QQuick3DWindowAttachment::pendingResourceCleanupQueue
extern "C" Q_DECL_EXPORT
QList<QSSGRenderGraphObject *> *ritual_get_24QQuick3DWindowAttachment27pendingResourceCleanupQueue(
    QQuick3DWindowAttachment *self) {
  return &self->pendingResourceCleanupQueue;
}

//  writes the data member QList<QSSGRenderGraphObject *>
//      QQuick3DWindowAttachment::pendingResourceCleanupQueue
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DWindowAttachment27pendingResourceCleanupQueue(
    QQuick3DWindowAttachment *self,
    const QList<QSSGRenderGraphObject *> *value) {
  self->pendingResourceCleanupQueue = *value;
}

//  reads the data member QList<QSSGRenderLayer *>
//      QQuick3DWindowAttachment::pendingLayerCleanupQueue
extern "C" Q_DECL_EXPORT
QList<QSSGRenderLayer *> *ritual_get_24QQuick3DWindowAttachment24pendingLayerCleanupQueue(
    QQuick3DWindowAttachment *self) {
  return &self->pendingLayerCleanupQueue;
}

//  writes the data member QList<QSSGRenderLayer *>
//      QQuick3DWindowAttachment::pendingLayerCleanupQueue
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DWindowAttachment24pendingLayerCleanupQueue(
    QQuick3DWindowAttachment *self,
    const QList<QSSGRenderLayer *> *value) {
  self->pendingLayerCleanupQueue = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSet<QSSGRenderGraphObject *>
//      QQuick3DWindowAttachment::resourceCleanupQueue
extern "C" Q_DECL_EXPORT
QSet<QSSGRenderGraphObject *> *ritual_get_24QQuick3DWindowAttachment20resourceCleanupQueue(
    QQuick3DWindowAttachment *self) {
  return &self->resourceCleanupQueue;
}

//  writes the data member QSet<QSSGRenderGraphObject *>
//      QQuick3DWindowAttachment::resourceCleanupQueue
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DWindowAttachment20resourceCleanupQueue(
    QQuick3DWindowAttachment *self,
    const QSet<QSSGRenderGraphObject *> *value) {
  self->resourceCleanupQueue = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick/QtQuick>
#include <QtQuick/qquickwindow.h>
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>

//  reads the data member QPointer<QQuickWindow>
//      QQuick3DWindowAttachment::m_window
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_get_24QQuick3DWindowAttachment8m_window(
    QQuick3DWindowAttachment *self) {
  return (self->m_window).data();
}

//  writes the data member QPointer<QQuickWindow>
//      QQuick3DWindowAttachment::m_window
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DWindowAttachment8m_window(
    QQuick3DWindowAttachment *self,
    QQuickWindow *value) {
  self->m_window = QPointer<QQuickWindow>(value);
}

//  reads the data member std::shared_ptr<QSSGRenderContextInterface>
//      QQuick3DWindowAttachment::m_rci
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderContextInterface> *ritual_get_24QQuick3DWindowAttachment5m_rci(
    QQuick3DWindowAttachment *self) {
  return new std::shared_ptr<QSSGRenderContextInterface>(self->m_rci);
}

//  writes the data member std::shared_ptr<QSSGRenderContextInterface>
//      QQuick3DWindowAttachment::m_rci
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DWindowAttachment5m_rci(
    QQuick3DWindowAttachment *self,
    const std::shared_ptr<QSSGRenderContextInterface> *value) {
  self->m_rci = value ? *value : std::shared_ptr<QSSGRenderContextInterface>();
}

//  a std::shared_ptr<QSSGRenderContextInterface> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRenderContextInterface *ritual_get_QQuick3DWindowAttachment__ssp_QSSGRenderContextInterface(
    std::shared_ptr<QSSGRenderContextInterface> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRenderContextInterface> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRenderContextInterface> *ritual_share_QQuick3DWindowAttachment__ssp_QSSGRenderContextInterface(
    QSSGRenderContextInterface *self) {
  return new std::shared_ptr<QSSGRenderContextInterface>(self);
}

//  a std::shared_ptr<QSSGRenderContextInterface> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuick3DWindowAttachment__ssp_QSSGRenderContextInterface(
    std::shared_ptr<QSSGRenderContextInterface> *self) {
  delete self;
}
