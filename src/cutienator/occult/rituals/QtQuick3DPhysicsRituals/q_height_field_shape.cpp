//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qheightfieldshape_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qtquick3dphysicsglobal_p.h>
#include <QtQuick3DPhysics/QtQuick3DPhysics>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qheightfieldshape_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qmetaobject.h>
#include <QtQuick3D/qquick3dobject.h>
#include <cstring>

//  A QHeightFieldShape that Python can take functions over in. Every QHeightFieldShape
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQHeightFieldShapeCall0)(const void *, int *);
typedef bool (*CuteQHeightFieldShapeCall1)(const void *, int *);
typedef void (*CuteQHeightFieldShapeCall2)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHeightFieldShapeCall3)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHeightFieldShapeCall4)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQHeightFieldShapeCall5)(const void *, int *);
typedef void * (*CuteQHeightFieldShapeCall6)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQHeightFieldShapeCall7)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQHeightFieldShapeCall8)(const void *, int *);
typedef void (*CuteQHeightFieldShapeCall9)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHeightFieldShapeCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHeightFieldShapeCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHeightFieldShapeCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHeightFieldShapeCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHeightFieldShapeCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQHeightFieldShape : public QHeightFieldShape {
public:
  using QHeightFieldShape::QHeightFieldShape;
  void *taken[15] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN23QAbstractCollisionShape16getPhysXGeometryEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QAbstractCollisionShape13isStaticShapeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject12markAllDirtyEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject7preSyncEv")) {
      taken[9] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  physx::PxGeometry *QHeightFieldShape::getPhysXGeometry()
  physx::PxGeometry *getPhysXGeometry() override {
    if (taken[0]) {
      int handled = 0;
      CuteQHeightFieldShapeCall0 call = reinterpret_cast<CuteQHeightFieldShapeCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<physx::PxGeometry *>(given);
    }
    return QHeightFieldShape::getPhysXGeometry();
  }

  //  bool QHeightFieldShape::isStaticShape() const
  bool isStaticShape() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQHeightFieldShapeCall1 call = reinterpret_cast<CuteQHeightFieldShapeCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QHeightFieldShape::isStaticShape();
  }

  //  void QQuick3DNode::markAllDirty()
  void markAllDirty() override {
    if (taken[2]) {
      int handled = 0;
      CuteQHeightFieldShapeCall2 call = reinterpret_cast<CuteQHeightFieldShapeCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DNode::markAllDirty();
  }

#if !defined(QT_NO_QOBJECT)
  //  void QQuick3DNode::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[3]) {
      int handled = 0;
      CuteQHeightFieldShapeCall3 call = reinterpret_cast<CuteQHeightFieldShapeCall3>(taken[3]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QQuick3DNode::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QQuick3DNode::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[4]) {
      int handled = 0;
      CuteQHeightFieldShapeCall4 call = reinterpret_cast<CuteQHeightFieldShapeCall4>(taken[4]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QQuick3DNode::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QQuick3DNode::componentComplete()
  void componentComplete() override {
    if (taken[5]) {
      int handled = 0;
      CuteQHeightFieldShapeCall5 call = reinterpret_cast<CuteQHeightFieldShapeCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DNode::componentComplete();
  }

  //  QSSGRenderGraphObject
  //      *QQuick3DNode::updateSpatialNode(QSSGRenderGraphObject *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[6]) {
      int handled = 0;
      CuteQHeightFieldShapeCall6 call = reinterpret_cast<CuteQHeightFieldShapeCall6>(taken[6]);
      void * given = call(this, node, &handled);
      if (handled) return static_cast<QSSGRenderGraphObject *>(given);
    }
    return QQuick3DNode::updateSpatialNode(node);
  }

  //  void QQuick3DNode::itemChange(ItemChange a0, const ItemChangeData
  //      &a1)
  void itemChange(
      QQuick3DObject::ItemChange a0,
      const QQuick3DObject::ItemChangeData &a1) override {
    if (taken[7]) {
      int handled = 0;
      CuteQHeightFieldShapeCall7 call = reinterpret_cast<CuteQHeightFieldShapeCall7>(taken[7]);
      call(this, static_cast<int>(a0), &a1, &handled);
      if (handled) return;
    }
    QQuick3DNode::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[8]) {
      int handled = 0;
      CuteQHeightFieldShapeCall8 call = reinterpret_cast<CuteQHeightFieldShapeCall8>(taken[8]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[9]) {
      int handled = 0;
      CuteQHeightFieldShapeCall9 call = reinterpret_cast<CuteQHeightFieldShapeCall9>(taken[9]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQHeightFieldShapeCall10 call = reinterpret_cast<CuteQHeightFieldShapeCall10>(taken[10]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQHeightFieldShapeCall11 call = reinterpret_cast<CuteQHeightFieldShapeCall11>(taken[11]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQHeightFieldShapeCall12 call = reinterpret_cast<CuteQHeightFieldShapeCall12>(taken[12]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQHeightFieldShapeCall13 call = reinterpret_cast<CuteQHeightFieldShapeCall13>(taken[13]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[14]) {
      int handled = 0;
      CuteQHeightFieldShapeCall14 call = reinterpret_cast<CuteQHeightFieldShapeCall14>(taken[14]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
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
    return cuteClassMeta ? cuteClassMeta : QHeightFieldShape::metaObject();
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
    return QHeightFieldShape::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QHeightFieldShape::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QHeightFieldShape10metaObjectEv(
    const QHeightFieldShape *self) {
  return self->metaObject();
}

//  void *QHeightFieldShape::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QHeightFieldShape11qt_metacastEPKc(
    QHeightFieldShape *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QHeightFieldShape::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QHeightFieldShape11qt_metacallEN11QMetaObject4CallEiPPv(
    QHeightFieldShape *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QHeightFieldShape::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QHeightFieldShape2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QHeightFieldShape::tr(s, c, n));
}

//  QHeightFieldShape::QHeightFieldShape()
extern "C" Q_DECL_EXPORT
QHeightFieldShape *ritual_ZN17QHeightFieldShapeC1Ev() {
  return new CuteQHeightFieldShape();
}

//  QHeightFieldShape::~QHeightFieldShape()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHeightFieldShapeD1Ev(QHeightFieldShape *self) {
  delete self;
}

//  physx::PxGeometry *QHeightFieldShape::getPhysXGeometry()
extern "C" Q_DECL_EXPORT
physx::PxGeometry *ritual_ZN17QHeightFieldShape16getPhysXGeometryEv(
    QHeightFieldShape *self) {
  return self->getPhysXGeometry();
}

//  const QUrl &QHeightFieldShape::source() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK17QHeightFieldShape6sourceEv(const QHeightFieldShape *self) {
  return new QUrl(self->source());
}

//  void QHeightFieldShape::setSource(const QUrl &newSource)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHeightFieldShape9setSourceERK4QUrl(
    QHeightFieldShape *self,
    const QUrl *newSource) {
  self->setSource(*newSource);
}

//  const QVector3D &QHeightFieldShape::hfOffset() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK17QHeightFieldShape8hfOffsetEv(
    const QHeightFieldShape *self) {
  return new QVector3D(self->hfOffset());
}

//  const QVector3D &QHeightFieldShape::extents() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK17QHeightFieldShape7extentsEv(
    const QHeightFieldShape *self) {
  return new QVector3D(self->extents());
}

//  void QHeightFieldShape::setExtents(const QVector3D &newExtents)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHeightFieldShape10setExtentsERK9QVector3D(
    QHeightFieldShape *self,
    const QVector3D *newExtents) {
  self->setExtents(*newExtents);
}

//  bool QHeightFieldShape::isStaticShape() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QHeightFieldShape13isStaticShapeEv(
    const QHeightFieldShape *self) {
  return self->isStaticShape();
}

//  QQuickImage *QHeightFieldShape::image() const
extern "C" Q_DECL_EXPORT
QQuickImage *ritual_ZNK17QHeightFieldShape5imageEv(
    const QHeightFieldShape *self) {
  return self->image();
}

//  void QHeightFieldShape::setImage(QQuickImage *newImage)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHeightFieldShape8setImageEP11QQuickImage(
    QHeightFieldShape *self,
    QQuickImage *newImage) {
  self->setImage(newImage);
}

//  void QHeightFieldShape::sourceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHeightFieldShape13sourceChangedEv(QHeightFieldShape *self) {
  self->sourceChanged();
}

//  void QHeightFieldShape::extentsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHeightFieldShape14extentsChangedEv(
    QHeightFieldShape *self) {
  self->extentsChanged();
}

//  void QHeightFieldShape::imageChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHeightFieldShape12imageChangedEv(QHeightFieldShape *self) {
  self->imageChanged();
}

//  void QHeightFieldShape::imageDestroyed(QObject *image)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHeightFieldShape14imageDestroyedEP7QObject(
    QHeightFieldShape *self,
    QObject *image) {
  self->imageDestroyed(image);
}

//  void QHeightFieldShape::imageGeometryChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHeightFieldShape20imageGeometryChangedEv(
    QHeightFieldShape *self) {
  self->imageGeometryChanged();
}

//  void QHeightFieldShape::updatePhysXGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHeightFieldShape19updatePhysXGeometryEv(
    QHeightFieldShape *self) {
  self->updatePhysXGeometry();
}

//  void QHeightFieldShape::updateExtents()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHeightFieldShape13updateExtentsEv(QHeightFieldShape *self) {
  self->updateExtents();
}

//  a Python function taken by a CuteQHeightFieldShape, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHeightFieldShape(
    QHeightFieldShape *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHeightFieldShape *>(self)->take(key, call);
}

//  the method list moc wrote for QHeightFieldShape, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHeightFieldShape() {
  return &QHeightFieldShape::staticMetaObject;
}

//  physx::PxGeometry *QHeightFieldShape::getPhysXGeometry()
extern "C" Q_DECL_EXPORT
physx::PxGeometry *ritual_own_ZN17QHeightFieldShape16getPhysXGeometryEv(
    QHeightFieldShape *self) {
  return self->QHeightFieldShape::getPhysXGeometry();
}

//  bool QHeightFieldShape::isStaticShape() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QHeightFieldShape13isStaticShapeEv(
    const QHeightFieldShape *self) {
  return self->QHeightFieldShape::isStaticShape();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuick3DPhysicsHeightField *
//      QHeightFieldShape::m_heightField
extern "C" Q_DECL_EXPORT
QQuick3DPhysicsHeightField *ritual_get_17QHeightFieldShape13m_heightField(
    QHeightFieldShape *self) {
  return self->m_heightField;
}

//  writes the data member QQuick3DPhysicsHeightField *
//      QHeightFieldShape::m_heightField
extern "C" Q_DECL_EXPORT
void ritual_set_17QHeightFieldShape13m_heightField(
    QHeightFieldShape *self,
    QQuick3DPhysicsHeightField *value) {
  self->m_heightField = value;
}

//  reads the data member physx::PxHeightFieldGeometry *
//      QHeightFieldShape::m_heightFieldGeometry
extern "C" Q_DECL_EXPORT
physx::PxHeightFieldGeometry *ritual_get_17QHeightFieldShape21m_heightFieldGeometry(
    QHeightFieldShape *self) {
  return self->m_heightFieldGeometry;
}

//  writes the data member physx::PxHeightFieldGeometry *
//      QHeightFieldShape::m_heightFieldGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_17QHeightFieldShape21m_heightFieldGeometry(
    QHeightFieldShape *self,
    physx::PxHeightFieldGeometry *value) {
  self->m_heightFieldGeometry = value;
}

//  reads the data member QVector3D QHeightFieldShape::m_hfOffset
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_17QHeightFieldShape10m_hfOffset(
    QHeightFieldShape *self) {
  return &self->m_hfOffset;
}

//  writes the data member QVector3D QHeightFieldShape::m_hfOffset
extern "C" Q_DECL_EXPORT
void ritual_set_17QHeightFieldShape10m_hfOffset(
    QHeightFieldShape *self,
    const QVector3D *value) {
  self->m_hfOffset = *value;
}

//  reads the data member QUrl QHeightFieldShape::m_heightMapSource
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_17QHeightFieldShape17m_heightMapSource(
    QHeightFieldShape *self) {
  return &self->m_heightMapSource;
}

//  writes the data member QUrl QHeightFieldShape::m_heightMapSource
extern "C" Q_DECL_EXPORT
void ritual_set_17QHeightFieldShape17m_heightMapSource(
    QHeightFieldShape *self,
    const QUrl *value) {
  self->m_heightMapSource = *value;
}

//  reads the data member bool QHeightFieldShape::m_dirtyPhysx
extern "C" Q_DECL_EXPORT
bool ritual_get_17QHeightFieldShape12m_dirtyPhysx(QHeightFieldShape *self) {
  return self->m_dirtyPhysx;
}

//  writes the data member bool QHeightFieldShape::m_dirtyPhysx
extern "C" Q_DECL_EXPORT
void ritual_set_17QHeightFieldShape12m_dirtyPhysx(
    QHeightFieldShape *self,
    bool value) {
  self->m_dirtyPhysx = value;
}

//  reads the data member QVector3D QHeightFieldShape::m_extents
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_17QHeightFieldShape9m_extents(
    QHeightFieldShape *self) {
  return &self->m_extents;
}

//  writes the data member QVector3D QHeightFieldShape::m_extents
extern "C" Q_DECL_EXPORT
void ritual_set_17QHeightFieldShape9m_extents(
    QHeightFieldShape *self,
    const QVector3D *value) {
  self->m_extents = *value;
}

//  reads the data member bool QHeightFieldShape::m_extentsSetExplicitly
extern "C" Q_DECL_EXPORT
bool ritual_get_17QHeightFieldShape22m_extentsSetExplicitly(
    QHeightFieldShape *self) {
  return self->m_extentsSetExplicitly;
}

//  writes the data member bool QHeightFieldShape::m_extentsSetExplicitly
extern "C" Q_DECL_EXPORT
void ritual_set_17QHeightFieldShape22m_extentsSetExplicitly(
    QHeightFieldShape *self,
    bool value) {
  self->m_extentsSetExplicitly = value;
}

//  reads the data member QQuickImage * QHeightFieldShape::m_image
extern "C" Q_DECL_EXPORT
QQuickImage *ritual_get_17QHeightFieldShape7m_image(
    QHeightFieldShape *self) {
  return self->m_image;
}

//  writes the data member QQuickImage * QHeightFieldShape::m_image
extern "C" Q_DECL_EXPORT
void ritual_set_17QHeightFieldShape7m_image(
    QHeightFieldShape *self,
    QQuickImage *value) {
  self->m_image = value;
}
