//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/cuboidgeometry_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/qtquick3dhelpersglobal_p.h>
#include <QtQuick3DHelpers/QtQuick3DHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/cuboidgeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QSize>

//  A CuboidGeometry that Python can take functions over in. Every CuboidGeometry
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteCuboidGeometryCall0)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteCuboidGeometryCall1)(const void *, int *);
typedef void (*CuteCuboidGeometryCall2)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteCuboidGeometryCall3)(const void *, int *);
typedef void (*CuteCuboidGeometryCall4)(const void *, int *);
typedef void (*CuteCuboidGeometryCall5)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteCuboidGeometryCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteCuboidGeometryCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCuboidGeometryCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCuboidGeometryCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCuboidGeometryCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCuboidGeometryCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCuboidGeometryCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteCuboidGeometry : public CuboidGeometry {
public:
  using CuboidGeometry::CuboidGeometry;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject12markAllDirtyEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject7preSyncEv")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QSSGRenderGraphObject
  //      *QQuick3DGeometry::updateSpatialNode(QSSGRenderGraphObject *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[0]) {
      int handled = 0;
      CuteCuboidGeometryCall0 call = reinterpret_cast<CuteCuboidGeometryCall0>(taken[0]);
      void * given = call(this, node, &handled);
      if (handled) return static_cast<QSSGRenderGraphObject *>(given);
    }
    return QQuick3DGeometry::updateSpatialNode(node);
  }

  //  void QQuick3DGeometry::markAllDirty()
  void markAllDirty() override {
    if (taken[1]) {
      int handled = 0;
      CuteCuboidGeometryCall1 call = reinterpret_cast<CuteCuboidGeometryCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DGeometry::markAllDirty();
  }

  //  void QQuick3DObject::itemChange(ItemChange a0, const ItemChangeData
  //      &a1)
  void itemChange(
      QQuick3DObject::ItemChange a0,
      const QQuick3DObject::ItemChangeData &a1) override {
    if (taken[2]) {
      int handled = 0;
      CuteCuboidGeometryCall2 call = reinterpret_cast<CuteCuboidGeometryCall2>(taken[2]);
      call(this, static_cast<int>(a0), &a1, &handled);
      if (handled) return;
    }
    QQuick3DObject::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[3]) {
      int handled = 0;
      CuteCuboidGeometryCall3 call = reinterpret_cast<CuteCuboidGeometryCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::componentComplete()
  void componentComplete() override {
    if (taken[4]) {
      int handled = 0;
      CuteCuboidGeometryCall4 call = reinterpret_cast<CuteCuboidGeometryCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::componentComplete();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[5]) {
      int handled = 0;
      CuteCuboidGeometryCall5 call = reinterpret_cast<CuteCuboidGeometryCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteCuboidGeometryCall6 call = reinterpret_cast<CuteCuboidGeometryCall6>(taken[6]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteCuboidGeometryCall7 call = reinterpret_cast<CuteCuboidGeometryCall7>(taken[7]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteCuboidGeometryCall8 call = reinterpret_cast<CuteCuboidGeometryCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteCuboidGeometryCall9 call = reinterpret_cast<CuteCuboidGeometryCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteCuboidGeometryCall10 call = reinterpret_cast<CuteCuboidGeometryCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int handled = 0;
      CuteCuboidGeometryCall11 call = reinterpret_cast<CuteCuboidGeometryCall11>(taken[11]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      CuteCuboidGeometryCall12 call = reinterpret_cast<CuteCuboidGeometryCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : CuboidGeometry::metaObject();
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
    return CuboidGeometry::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *CuboidGeometry::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14CuboidGeometry10metaObjectEv(
    const CuboidGeometry *self) {
  return self->metaObject();
}

//  void *CuboidGeometry::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14CuboidGeometry11qt_metacastEPKc(
    CuboidGeometry *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int CuboidGeometry::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14CuboidGeometry11qt_metacallEN11QMetaObject4CallEiPPv(
    CuboidGeometry *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString CuboidGeometry::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14CuboidGeometry2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(CuboidGeometry::tr(s, c, n));
}

//  CuboidGeometry::CuboidGeometry(QQuick3DObject *parent)
extern "C" Q_DECL_EXPORT
CuboidGeometry *ritual_ZN14CuboidGeometryC1EP14QQuick3DObject(
    QQuick3DObject *parent) {
  return new CuteCuboidGeometry(parent);
}

//  CuboidGeometry::~CuboidGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometryD1Ev(CuboidGeometry *self) {
  delete self;
}

//  float CuboidGeometry::xExtent() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK14CuboidGeometry7xExtentEv(const CuboidGeometry *self) {
  return self->xExtent();
}

//  void CuboidGeometry::setXExtent(float newXExtent)
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry10setXExtentEf(
    CuboidGeometry *self,
    float newXExtent) {
  self->setXExtent(newXExtent);
}

//  float CuboidGeometry::yExtent() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK14CuboidGeometry7yExtentEv(const CuboidGeometry *self) {
  return self->yExtent();
}

//  void CuboidGeometry::setYExtent(float newYExtent)
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry10setYExtentEf(
    CuboidGeometry *self,
    float newYExtent) {
  self->setYExtent(newYExtent);
}

//  float CuboidGeometry::zExtent() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK14CuboidGeometry7zExtentEv(const CuboidGeometry *self) {
  return self->zExtent();
}

//  void CuboidGeometry::setZExtent(float newZExtent)
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry10setZExtentEf(
    CuboidGeometry *self,
    float newZExtent) {
  self->setZExtent(newZExtent);
}

//  QSize CuboidGeometry::yzMeshResolution() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK14CuboidGeometry16yzMeshResolutionEv(
    const CuboidGeometry *self) {
  return new QSize(self->yzMeshResolution());
}

//  void CuboidGeometry::setYzMeshResolution(const QSize
//      &newYzMeshResolution)
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry19setYzMeshResolutionERK5QSize(
    CuboidGeometry *self,
    const QSize *newYzMeshResolution) {
  self->setYzMeshResolution(*newYzMeshResolution);
}

//  QSize CuboidGeometry::xzMeshResolution() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK14CuboidGeometry16xzMeshResolutionEv(
    const CuboidGeometry *self) {
  return new QSize(self->xzMeshResolution());
}

//  void CuboidGeometry::setXzMeshResolution(const QSize
//      &newXzMeshResolution)
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry19setXzMeshResolutionERK5QSize(
    CuboidGeometry *self,
    const QSize *newXzMeshResolution) {
  self->setXzMeshResolution(*newXzMeshResolution);
}

//  QSize CuboidGeometry::xyMeshResolution() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK14CuboidGeometry16xyMeshResolutionEv(
    const CuboidGeometry *self) {
  return new QSize(self->xyMeshResolution());
}

//  void CuboidGeometry::setXyMeshResolution(const QSize
//      &newXyMeshResolution)
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry19setXyMeshResolutionERK5QSize(
    CuboidGeometry *self,
    const QSize *newXyMeshResolution) {
  self->setXyMeshResolution(*newXyMeshResolution);
}

//  bool CuboidGeometry::asynchronous() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14CuboidGeometry12asynchronousEv(const CuboidGeometry *self) {
  return self->asynchronous();
}

//  void CuboidGeometry::setAsynchronous(bool newAsynchronous)
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry15setAsynchronousEb(
    CuboidGeometry *self,
    bool newAsynchronous) {
  self->setAsynchronous(newAsynchronous);
}

//  Status CuboidGeometry::status() const
extern "C" Q_DECL_EXPORT
CuboidGeometry::Status ritual_ZNK14CuboidGeometry6statusEv(
    const CuboidGeometry *self) {
  return self->status();
}

//  void CuboidGeometry::doUpdateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry16doUpdateGeometryEv(CuboidGeometry *self) {
  self->doUpdateGeometry();
}

//  void CuboidGeometry::requestFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry15requestFinishedEv(CuboidGeometry *self) {
  self->requestFinished();
}

//  void CuboidGeometry::xExtentChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry14xExtentChangedEv(CuboidGeometry *self) {
  self->xExtentChanged();
}

//  void CuboidGeometry::yExtentChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry14yExtentChangedEv(CuboidGeometry *self) {
  self->yExtentChanged();
}

//  void CuboidGeometry::zExtentChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry14zExtentChangedEv(CuboidGeometry *self) {
  self->zExtentChanged();
}

//  void CuboidGeometry::yzMeshResolutionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry23yzMeshResolutionChangedEv(
    CuboidGeometry *self) {
  self->yzMeshResolutionChanged();
}

//  void CuboidGeometry::xzMeshResolutionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry23xzMeshResolutionChangedEv(
    CuboidGeometry *self) {
  self->xzMeshResolutionChanged();
}

//  void CuboidGeometry::xyMeshResolutionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry23xyMeshResolutionChangedEv(
    CuboidGeometry *self) {
  self->xyMeshResolutionChanged();
}

//  void CuboidGeometry::asynchronousChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry19asynchronousChangedEv(CuboidGeometry *self) {
  self->asynchronousChanged();
}

//  void CuboidGeometry::statusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry13statusChangedEv(CuboidGeometry *self) {
  self->statusChanged();
}

//  void CuboidGeometry::scheduleGeometryUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry22scheduleGeometryUpdateEv(
    CuboidGeometry *self) {
  self->scheduleGeometryUpdate();
}

//  void CuboidGeometry::updateGeometry(const GeometryData &geometryData)
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry14updateGeometryERKNS_12GeometryDataE(
    CuboidGeometry *self,
    const CuboidGeometry::GeometryData *geometryData) {
  self->updateGeometry(*geometryData);
}

//  CuboidGeometry::GeometryData CuboidGeometry::generateCuboidGeometry(float
//      xExtent, float yExtent, float zExtent, QSize yzMeshResolution, QSize
//      xzMeshResolution, QSize xyMeshResolution)
extern "C" Q_DECL_EXPORT
CuboidGeometry::GeometryData *ritual_ZN14CuboidGeometry22generateCuboidGeometryEfff5QSizeS0_S0_(
    float xExtent,
    float yExtent,
    float zExtent,
    const QSize *yzMeshResolution,
    const QSize *xzMeshResolution,
    const QSize *xyMeshResolution) {
  return new CuboidGeometry::GeometryData(
      CuboidGeometry::generateCuboidGeometry(
          xExtent,
          yExtent,
          zExtent,
          *yzMeshResolution,
          *xzMeshResolution,
          *xyMeshResolution));
}

#if QT_CONFIG(concurrent)
//  void CuboidGeometry::generateCuboidGeometryAsync(QPromise<CuboidGeometry:
//      :GeometryData> &promise, float xExtent, float yExtent, float zExtent,
//      QSize yzMeshResolution, QSize xzMeshResolution, QSize
//      xyMeshResolution)
extern "C" Q_DECL_EXPORT
void ritual_ZN14CuboidGeometry27generateCuboidGeometryAsyncER8QPromiseINS_12GeometryDataEEfff5QSizeS4_S4_(
    QPromise<CuboidGeometry::GeometryData> *promise,
    float xExtent,
    float yExtent,
    float zExtent,
    const QSize *yzMeshResolution,
    const QSize *xzMeshResolution,
    const QSize *xyMeshResolution) {
  CuboidGeometry::generateCuboidGeometryAsync(
      *promise,
      xExtent,
      yExtent,
      zExtent,
      *yzMeshResolution,
      *xzMeshResolution,
      *xyMeshResolution);
}
#endif  // QT_CONFIG(concurrent)

//  a Python function taken by a CuteCuboidGeometry, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_CuboidGeometry(
    CuboidGeometry *self,
    const char *key,
    void *call) {
  return static_cast<CuteCuboidGeometry *>(self)->take(key, call);
}

//  the method list moc wrote for CuboidGeometry, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_CuboidGeometry() {
  return &CuboidGeometry::staticMetaObject;
}

//  a CuboidGeometry::GeometryData a ritual of CuboidGeometry gave
extern "C" Q_DECL_EXPORT
void ritual_drop_CuboidGeometry__CuboidGeometry_GeometryData(
    CuboidGeometry::GeometryData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member float CuboidGeometry::m_xExtent
extern "C" Q_DECL_EXPORT
float ritual_get_14CuboidGeometry9m_xExtent(CuboidGeometry *self) {
  return self->m_xExtent;
}

//  writes the data member float CuboidGeometry::m_xExtent
extern "C" Q_DECL_EXPORT
void ritual_set_14CuboidGeometry9m_xExtent(
    CuboidGeometry *self,
    float value) {
  self->m_xExtent = value;
}

//  reads the data member float CuboidGeometry::m_yExtent
extern "C" Q_DECL_EXPORT
float ritual_get_14CuboidGeometry9m_yExtent(CuboidGeometry *self) {
  return self->m_yExtent;
}

//  writes the data member float CuboidGeometry::m_yExtent
extern "C" Q_DECL_EXPORT
void ritual_set_14CuboidGeometry9m_yExtent(
    CuboidGeometry *self,
    float value) {
  self->m_yExtent = value;
}

//  reads the data member float CuboidGeometry::m_zExtent
extern "C" Q_DECL_EXPORT
float ritual_get_14CuboidGeometry9m_zExtent(CuboidGeometry *self) {
  return self->m_zExtent;
}

//  writes the data member float CuboidGeometry::m_zExtent
extern "C" Q_DECL_EXPORT
void ritual_set_14CuboidGeometry9m_zExtent(
    CuboidGeometry *self,
    float value) {
  self->m_zExtent = value;
}

//  reads the data member QSize CuboidGeometry::m_yzMeshResolution
extern "C" Q_DECL_EXPORT
QSize *ritual_get_14CuboidGeometry18m_yzMeshResolution(
    CuboidGeometry *self) {
  return &self->m_yzMeshResolution;
}

//  writes the data member QSize CuboidGeometry::m_yzMeshResolution
extern "C" Q_DECL_EXPORT
void ritual_set_14CuboidGeometry18m_yzMeshResolution(
    CuboidGeometry *self,
    const QSize *value) {
  self->m_yzMeshResolution = *value;
}

//  reads the data member QSize CuboidGeometry::m_xzMeshResolution
extern "C" Q_DECL_EXPORT
QSize *ritual_get_14CuboidGeometry18m_xzMeshResolution(
    CuboidGeometry *self) {
  return &self->m_xzMeshResolution;
}

//  writes the data member QSize CuboidGeometry::m_xzMeshResolution
extern "C" Q_DECL_EXPORT
void ritual_set_14CuboidGeometry18m_xzMeshResolution(
    CuboidGeometry *self,
    const QSize *value) {
  self->m_xzMeshResolution = *value;
}

//  reads the data member QSize CuboidGeometry::m_xyMeshResolution
extern "C" Q_DECL_EXPORT
QSize *ritual_get_14CuboidGeometry18m_xyMeshResolution(
    CuboidGeometry *self) {
  return &self->m_xyMeshResolution;
}

//  writes the data member QSize CuboidGeometry::m_xyMeshResolution
extern "C" Q_DECL_EXPORT
void ritual_set_14CuboidGeometry18m_xyMeshResolution(
    CuboidGeometry *self,
    const QSize *value) {
  self->m_xyMeshResolution = *value;
}

//  reads the data member bool CuboidGeometry::m_asynchronous
extern "C" Q_DECL_EXPORT
bool ritual_get_14CuboidGeometry14m_asynchronous(CuboidGeometry *self) {
  return self->m_asynchronous;
}

//  writes the data member bool CuboidGeometry::m_asynchronous
extern "C" Q_DECL_EXPORT
void ritual_set_14CuboidGeometry14m_asynchronous(
    CuboidGeometry *self,
    bool value) {
  self->m_asynchronous = value;
}

//  reads the data member Status CuboidGeometry::m_status
extern "C" Q_DECL_EXPORT
CuboidGeometry::Status ritual_get_14CuboidGeometry8m_status(
    CuboidGeometry *self) {
  return self->m_status;
}

//  writes the data member Status CuboidGeometry::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_14CuboidGeometry8m_status(
    CuboidGeometry *self,
    CuboidGeometry::Status value) {
  self->m_status = value;
}

//  reads the data member bool CuboidGeometry::m_geometryUpdateRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_14CuboidGeometry25m_geometryUpdateRequested(
    CuboidGeometry *self) {
  return self->m_geometryUpdateRequested;
}

//  writes the data member bool CuboidGeometry::m_geometryUpdateRequested
extern "C" Q_DECL_EXPORT
void ritual_set_14CuboidGeometry25m_geometryUpdateRequested(
    CuboidGeometry *self,
    bool value) {
  self->m_geometryUpdateRequested = value;
}

//  reads the data member bool CuboidGeometry::m_pendingAsyncUpdate
extern "C" Q_DECL_EXPORT
bool ritual_get_14CuboidGeometry20m_pendingAsyncUpdate(
    CuboidGeometry *self) {
  return self->m_pendingAsyncUpdate;
}

//  writes the data member bool CuboidGeometry::m_pendingAsyncUpdate
extern "C" Q_DECL_EXPORT
void ritual_set_14CuboidGeometry20m_pendingAsyncUpdate(
    CuboidGeometry *self,
    bool value) {
  self->m_pendingAsyncUpdate = value;
}
