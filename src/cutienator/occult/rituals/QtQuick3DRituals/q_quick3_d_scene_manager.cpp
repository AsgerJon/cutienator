//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenemanager_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dscenemanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuick3DSceneManager that Python can take functions over in. Every QQuick3DSceneManager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DSceneManagerCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DSceneManagerCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DSceneManagerCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DSceneManagerCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DSceneManagerCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DSceneManagerCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DSceneManagerCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DSceneManager : public QQuick3DSceneManager {
public:
  using QQuick3DSceneManager::QQuick3DSceneManager;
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
      CuteQQuick3DSceneManagerCall0 call = reinterpret_cast<CuteQQuick3DSceneManagerCall0>(taken[0]);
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
      CuteQQuick3DSceneManagerCall1 call = reinterpret_cast<CuteQQuick3DSceneManagerCall1>(taken[1]);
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
      CuteQQuick3DSceneManagerCall2 call = reinterpret_cast<CuteQQuick3DSceneManagerCall2>(taken[2]);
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
      CuteQQuick3DSceneManagerCall3 call = reinterpret_cast<CuteQQuick3DSceneManagerCall3>(taken[3]);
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
      CuteQQuick3DSceneManagerCall4 call = reinterpret_cast<CuteQQuick3DSceneManagerCall4>(taken[4]);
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
      CuteQQuick3DSceneManagerCall5 call = reinterpret_cast<CuteQQuick3DSceneManagerCall5>(taken[5]);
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
      CuteQQuick3DSceneManagerCall6 call = reinterpret_cast<CuteQQuick3DSceneManagerCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQuick3DSceneManager::metaObject();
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
    return QQuick3DSceneManager::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DSceneManager::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QQuick3DSceneManager10metaObjectEv(
    const QQuick3DSceneManager *self) {
  return self->metaObject();
}

//  void *QQuick3DSceneManager::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QQuick3DSceneManager11qt_metacastEPKc(
    QQuick3DSceneManager *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DSceneManager::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQuick3DSceneManager11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DSceneManager *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DSceneManager::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QQuick3DSceneManager2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DSceneManager::tr(s, c, n));
}

//  QQuick3DSceneManager::QQuick3DSceneManager(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuick3DSceneManager *ritual_ZN20QQuick3DSceneManagerC1EP7QObject(
    QObject *parent) {
  return new CuteQQuick3DSceneManager(parent);
}

//  QQuick3DSceneManager::~QQuick3DSceneManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManagerD1Ev(QQuick3DSceneManager *self) {
  delete self;
}

//  void QQuick3DSceneManager::setWindow(QQuickWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager9setWindowEP12QQuickWindow(
    QQuick3DSceneManager *self,
    QQuickWindow *window) {
  self->setWindow(window);
}

//  QQuickWindow *QQuick3DSceneManager::window()
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_ZN20QQuick3DSceneManager6windowEv(
    QQuick3DSceneManager *self) {
  return self->window();
}

//  void QQuick3DSceneManager::dirtyItem(QQuick3DObject *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager9dirtyItemEP14QQuick3DObject(
    QQuick3DSceneManager *self,
    QQuick3DObject *item) {
  self->dirtyItem(item);
}

//  void QQuick3DSceneManager::requestUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager13requestUpdateEv(
    QQuick3DSceneManager *self) {
  self->requestUpdate();
}

//  void QQuick3DSceneManager::cleanup(QSSGRenderGraphObject *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager7cleanupEP21QSSGRenderGraphObject(
    QQuick3DSceneManager *self,
    QSSGRenderGraphObject *item) {
  self->cleanup(item);
}

//  void QQuick3DSceneManager::polishItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager11polishItemsEv(
    QQuick3DSceneManager *self) {
  self->polishItems();
}

//  void QQuick3DSceneManager::forcePolish()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager11forcePolishEv(
    QQuick3DSceneManager *self) {
  self->forcePolish();
}

//  void QQuick3DSceneManager::sync()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager4syncEv(QQuick3DSceneManager *self) {
  self->sync();
}

//  void QQuick3DSceneManager::preSync()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager7preSyncEv(QQuick3DSceneManager *self) {
  self->preSync();
}

//  SyncResult QQuick3DSceneManager::cleanupNodes()
extern "C" Q_DECL_EXPORT
QQuick3DSceneManager::SyncResult ritual_ZN20QQuick3DSceneManager12cleanupNodesEv(
    QQuick3DSceneManager *self) {
  return self->cleanupNodes();
}

//  SyncResult QQuick3DSceneManager::updateDirtyResourceNodes()
extern "C" Q_DECL_EXPORT
QQuick3DSceneManager::SyncResult ritual_ZN20QQuick3DSceneManager24updateDirtyResourceNodesEv(
    QQuick3DSceneManager *self) {
  return self->updateDirtyResourceNodes();
}

//  void QQuick3DSceneManager::updateDirtySpatialNodes()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager23updateDirtySpatialNodesEv(
    QQuick3DSceneManager *self) {
  self->updateDirtySpatialNodes();
}

//  SyncResult QQuick3DSceneManager::updateDiryExtensions()
extern "C" Q_DECL_EXPORT
QQuick3DSceneManager::SyncResult ritual_ZN20QQuick3DSceneManager20updateDiryExtensionsEv(
    QQuick3DSceneManager *self) {
  return self->updateDiryExtensions();
}

//  SyncResult QQuick3DSceneManager::updateDirtyResourceSecondPass()
extern "C" Q_DECL_EXPORT
QQuick3DSceneManager::SyncResult ritual_ZN20QQuick3DSceneManager29updateDirtyResourceSecondPassEv(
    QQuick3DSceneManager *self) {
  return self->updateDirtyResourceSecondPass();
}

//  void QQuick3DSceneManager::updateDirtyResource(QQuick3DObject
//      *resourceObject)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager19updateDirtyResourceEP14QQuick3DObject(
    QQuick3DSceneManager *self,
    QQuick3DObject *resourceObject) {
  self->updateDirtyResource(resourceObject);
}

//  void QQuick3DSceneManager::updateDirtySpatialNode(QQuick3DNode
//      *spatialNode)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager22updateDirtySpatialNodeEP12QQuick3DNode(
    QQuick3DSceneManager *self,
    QQuick3DNode *spatialNode) {
  self->updateDirtySpatialNode(spatialNode);
}

//  void QQuick3DSceneManager::updateBoundingBoxes(QSSGBufferManager &mgr)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager19updateBoundingBoxesER17QSSGBufferManager(
    QQuick3DSceneManager *self,
    QSSGBufferManager *mgr) {
  self->updateBoundingBoxes(*mgr);
}

//  QQuick3DObject *QQuick3DSceneManager::lookUpNode(const
//      QSSGRenderGraphObject *node) const
extern "C" Q_DECL_EXPORT
QQuick3DObject *ritual_ZNK20QQuick3DSceneManager10lookUpNodeEPK21QSSGRenderGraphObject(
    const QQuick3DSceneManager *self,
    const QSSGRenderGraphObject *node) {
  return self->lookUpNode(node);
}

//  size_t
//      QQuick3DSceneManager::resourceListIndex(QSSGRenderGraphObject::Type
//      type)
extern "C" Q_DECL_EXPORT
size_t ritual_ZN20QQuick3DSceneManager17resourceListIndexEN21QSSGRenderGraphObject4TypeE(
    QSSGRenderGraphObject::Type type) {
  return QQuick3DSceneManager::resourceListIndex(type);
}

//  size_t QQuick3DSceneManager::nodeListIndex(QSSGRenderGraphObject::Type
//      type)
extern "C" Q_DECL_EXPORT
size_t ritual_ZN20QQuick3DSceneManager13nodeListIndexEN21QSSGRenderGraphObject4TypeE(
    QSSGRenderGraphObject::Type type) {
  return QQuick3DSceneManager::nodeListIndex(type);
}

//  size_t
//      QQuick3DSceneManager::extensionListIndex(QSSGRenderGraphObject::Type
//      type)
extern "C" Q_DECL_EXPORT
size_t ritual_ZN20QQuick3DSceneManager18extensionListIndexEN21QSSGRenderGraphObject4TypeE(
    QSSGRenderGraphObject::Type type) {
  return QQuick3DSceneManager::extensionListIndex(type);
}

//  QQuick3DWindowAttachment
//      *QQuick3DSceneManager::getOrSetWindowAttachment(QQuickWindow &window)
extern "C" Q_DECL_EXPORT
QQuick3DWindowAttachment *ritual_ZN20QQuick3DSceneManager24getOrSetWindowAttachmentER12QQuickWindow(
    QQuickWindow *window) {
  return QQuick3DSceneManager::getOrSetWindowAttachment(*window);
}

//  void QQuick3DSceneManager::needsUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager11needsUpdateEv(
    QQuick3DSceneManager *self) {
  self->needsUpdate();
}

//  void QQuick3DSceneManager::windowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager13windowChangedEv(
    QQuick3DSceneManager *self) {
  self->windowChanged();
}

//  SyncResult QQuick3DSceneManager::updateResources(QQuick3DObject
//      **listHead)
extern "C" Q_DECL_EXPORT
QQuick3DSceneManager::SyncResult ritual_ZN20QQuick3DSceneManager15updateResourcesEPP14QQuick3DObject(
    QQuick3DSceneManager *self,
    QQuick3DObject **listHead) {
  return self->updateResources(listHead);
}

//  void QQuick3DSceneManager::updateNodes(QQuick3DObject **listHead)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuick3DSceneManager11updateNodesEPP14QQuick3DObject(
    QQuick3DSceneManager *self,
    QQuick3DObject **listHead) {
  self->updateNodes(listHead);
}

//  SyncResult QQuick3DSceneManager::updateExtensions(QQuick3DObject
//      **listHead)
extern "C" Q_DECL_EXPORT
QQuick3DSceneManager::SyncResult ritual_ZN20QQuick3DSceneManager16updateExtensionsEPP14QQuick3DObject(
    QQuick3DSceneManager *self,
    QQuick3DObject **listHead) {
  return self->updateExtensions(listHead);
}

//  a Python function taken by a CuteQQuick3DSceneManager, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DSceneManager(
    QQuick3DSceneManager *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DSceneManager *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DSceneManager, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DSceneManager() {
  return &QQuick3DSceneManager::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3D/qquick3dobject.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#include <QtQuick3DRuntimeRender/ssg/qssgrendergraphobject.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qsgtexture.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderuserpass_p.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QQuick3DObject *>
//      QQuick3DSceneManager::dirtyBoundingBoxList
extern "C" Q_DECL_EXPORT
QList<QQuick3DObject *> *ritual_get_20QQuick3DSceneManager20dirtyBoundingBoxList(
    QQuick3DSceneManager *self) {
  return &self->dirtyBoundingBoxList;
}

//  writes the data member QList<QQuick3DObject *>
//      QQuick3DSceneManager::dirtyBoundingBoxList
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager20dirtyBoundingBoxList(
    QQuick3DSceneManager *self,
    const QList<QQuick3DObject *> *value) {
  self->dirtyBoundingBoxList = *value;
}

//  reads the data member QList<QSSGRenderGraphObject *>
//      QQuick3DSceneManager::resourceCleanupQueue
extern "C" Q_DECL_EXPORT
QList<QSSGRenderGraphObject *> *ritual_get_20QQuick3DSceneManager20resourceCleanupQueue(
    QQuick3DSceneManager *self) {
  return &self->resourceCleanupQueue;
}

//  writes the data member QList<QSSGRenderGraphObject *>
//      QQuick3DSceneManager::resourceCleanupQueue
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager20resourceCleanupQueue(
    QQuick3DSceneManager *self,
    const QList<QSSGRenderGraphObject *> *value) {
  self->resourceCleanupQueue = *value;
}

//  reads the data member QVector<QSGDynamicTexture *>
//      QQuick3DSceneManager::qsgDynamicTextures
extern "C" Q_DECL_EXPORT
QList<QSGDynamicTexture *> *ritual_get_20QQuick3DSceneManager18qsgDynamicTextures(
    QQuick3DSceneManager *self) {
  return &self->qsgDynamicTextures;
}

//  writes the data member QVector<QSGDynamicTexture *>
//      QQuick3DSceneManager::qsgDynamicTextures
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager18qsgDynamicTextures(
    QQuick3DSceneManager *self,
    const QList<QSGDynamicTexture *> *value) {
  self->qsgDynamicTextures = *value;
}

//  reads the data member QList<QSSGRenderExtension *>
//      QQuick3DSceneManager::autoRegisteredExtensions
extern "C" Q_DECL_EXPORT
QList<QSSGRenderExtension *> *ritual_get_20QQuick3DSceneManager24autoRegisteredExtensions(
    QQuick3DSceneManager *self) {
  return &self->autoRegisteredExtensions;
}

//  writes the data member QList<QSSGRenderExtension *>
//      QQuick3DSceneManager::autoRegisteredExtensions
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager24autoRegisteredExtensions(
    QQuick3DSceneManager *self,
    const QList<QSSGRenderExtension *> *value) {
  self->autoRegisteredExtensions = *value;
}

//  reads the data member QList<QSSGRenderUserPass *>
//      QQuick3DSceneManager::userRenderPasses
extern "C" Q_DECL_EXPORT
QList<QSSGRenderUserPass *> *ritual_get_20QQuick3DSceneManager16userRenderPasses(
    QQuick3DSceneManager *self) {
  return &self->userRenderPasses;
}

//  writes the data member QList<QSSGRenderUserPass *>
//      QQuick3DSceneManager::userRenderPasses
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager16userRenderPasses(
    QQuick3DSceneManager *self,
    const QList<QSSGRenderUserPass *> *value) {
  self->userRenderPasses = *value;
}

//  reads the data member QQuickWindow * QQuick3DSceneManager::m_window
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_get_20QQuick3DSceneManager8m_window(
    QQuick3DSceneManager *self) {
  return self->m_window;
}

//  writes the data member QQuickWindow * QQuick3DSceneManager::m_window
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager8m_window(
    QQuick3DSceneManager *self,
    QQuickWindow *value) {
  self->m_window = value;
}

//  reads the data member int QQuick3DSceneManager::inputHandlingEnabled
extern "C" Q_DECL_EXPORT
int ritual_get_20QQuick3DSceneManager20inputHandlingEnabled(
    QQuick3DSceneManager *self) {
  return self->inputHandlingEnabled;
}

//  writes the data member int QQuick3DSceneManager::inputHandlingEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager20inputHandlingEnabled(
    QQuick3DSceneManager *self,
    int value) {
  self->inputHandlingEnabled = value;
}

//  reads the data member bool QQuick3DSceneManager::sharedResourceRemoved
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQuick3DSceneManager21sharedResourceRemoved(
    QQuick3DSceneManager *self) {
  return self->sharedResourceRemoved;
}

//  writes the data member bool QQuick3DSceneManager::sharedResourceRemoved
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager21sharedResourceRemoved(
    QQuick3DSceneManager *self,
    bool value) {
  self->sharedResourceRemoved = value;
}

//  reads the data member bool
//      QQuick3DSceneManager::autoRegisteredExtensionsDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQuick3DSceneManager29autoRegisteredExtensionsDirty(
    QQuick3DSceneManager *self) {
  return self->autoRegisteredExtensionsDirty;
}

//  writes the data member bool
//      QQuick3DSceneManager::autoRegisteredExtensionsDirty
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager29autoRegisteredExtensionsDirty(
    QQuick3DSceneManager *self,
    bool value) {
  self->autoRegisteredExtensionsDirty = value;
}

//  QList<QQuick3DSceneManager *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DSceneManager *> *ritual_list_make_QQuick3DSceneManager_ptr() {
  return new QList<QQuick3DSceneManager *>();
}

//  void QList<QQuick3DSceneManager *>::append(const QQuick3DSceneManager *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DSceneManager_ptr(
    QList<QQuick3DSceneManager *> *self,
    QQuick3DSceneManager *element) {
  self->append(element);
}

//  qsizetype QList<QQuick3DSceneManager *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DSceneManager_ptr(
    const QList<QQuick3DSceneManager *> *self) {
  return self->size();
}

//  const QQuick3DSceneManager * &QList<QQuick3DSceneManager *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQuick3DSceneManager *ritual_list_at_QQuick3DSceneManager_ptr(
    const QList<QQuick3DSceneManager *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuick3DSceneManager *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DSceneManager_ptr(
    QList<QQuick3DSceneManager *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QSet<QQuick3DObject *>
//      QQuick3DSceneManager::dirtySecondPassResources
extern "C" Q_DECL_EXPORT
QSet<QQuick3DObject *> *ritual_get_20QQuick3DSceneManager24dirtySecondPassResources(
    QQuick3DSceneManager *self) {
  return &self->dirtySecondPassResources;
}

//  writes the data member QSet<QQuick3DObject *>
//      QQuick3DSceneManager::dirtySecondPassResources
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager24dirtySecondPassResources(
    QQuick3DSceneManager *self,
    const QSet<QQuick3DObject *> *value) {
  self->dirtySecondPassResources = *value;
}

//  reads the data member QSet<QSSGRenderGraphObject *>
//      QQuick3DSceneManager::cleanupNodeList
extern "C" Q_DECL_EXPORT
QSet<QSSGRenderGraphObject *> *ritual_get_20QQuick3DSceneManager15cleanupNodeList(
    QQuick3DSceneManager *self) {
  return &self->cleanupNodeList;
}

//  writes the data member QSet<QSSGRenderGraphObject *>
//      QQuick3DSceneManager::cleanupNodeList
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager15cleanupNodeList(
    QQuick3DSceneManager *self,
    const QSet<QSSGRenderGraphObject *> *value) {
  self->cleanupNodeList = *value;
}

//  reads the data member QSet<QQuick3DObject *>
//      QQuick3DSceneManager::parentlessItems
extern "C" Q_DECL_EXPORT
QSet<QQuick3DObject *> *ritual_get_20QQuick3DSceneManager15parentlessItems(
    QQuick3DSceneManager *self) {
  return &self->parentlessItems;
}

//  writes the data member QSet<QQuick3DObject *>
//      QQuick3DSceneManager::parentlessItems
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager15parentlessItems(
    QQuick3DSceneManager *self,
    const QSet<QQuick3DObject *> *value) {
  self->parentlessItems = *value;
}

//  reads the data member QHash<QSSGRenderGraphObject *, QQuick3DObject *>
//      QQuick3DSceneManager::m_nodeMap
extern "C" Q_DECL_EXPORT
QHash<QSSGRenderGraphObject *, QQuick3DObject *> *ritual_get_20QQuick3DSceneManager9m_nodeMap(
    QQuick3DSceneManager *self) {
  return &self->m_nodeMap;
}

//  writes the data member QHash<QSSGRenderGraphObject *, QQuick3DObject *>
//      QQuick3DSceneManager::m_nodeMap
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager9m_nodeMap(
    QQuick3DSceneManager *self,
    const QHash<QSSGRenderGraphObject *, QQuick3DObject *> *value) {
  self->m_nodeMap = *value;
}

//  reads the data member QSet<QSSGRenderGraphObject *>
//      QQuick3DSceneManager::resourceLoaders
extern "C" Q_DECL_EXPORT
QSet<QSSGRenderGraphObject *> *ritual_get_20QQuick3DSceneManager15resourceLoaders(
    QQuick3DSceneManager *self) {
  return &self->resourceLoaders;
}

//  writes the data member QSet<QSSGRenderGraphObject *>
//      QQuick3DSceneManager::resourceLoaders
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager15resourceLoaders(
    QQuick3DSceneManager *self,
    const QSet<QSSGRenderGraphObject *> *value) {
  self->resourceLoaders = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QQuick3DWindowAttachment>
//      QQuick3DSceneManager::wattached
extern "C" Q_DECL_EXPORT
QQuick3DWindowAttachment *ritual_get_20QQuick3DSceneManager9wattached(
    QQuick3DSceneManager *self) {
  return (self->wattached).data();
}

//  writes the data member QPointer<QQuick3DWindowAttachment>
//      QQuick3DSceneManager::wattached
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuick3DSceneManager9wattached(
    QQuick3DSceneManager *self,
    QQuick3DWindowAttachment *value) {
  self->wattached = QPointer<QQuick3DWindowAttachment>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QQuick3DSceneManager *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DSceneManager_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DSceneManager *>>());
}

//  the QMetaSequence of QList<QQuick3DSceneManager *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DSceneManager_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DSceneManager *>>());
}
