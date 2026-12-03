//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/planegeometry_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/qtquick3dhelpersglobal_p.h>
#include <QtQuick3DHelpers/QtQuick3DHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/planegeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QSize>

//  A PlaneGeometry that Python can take functions over in. Every PlaneGeometry
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CutePlaneGeometryCall0)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CutePlaneGeometryCall1)(const void *, int *);
typedef void (*CutePlaneGeometryCall2)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CutePlaneGeometryCall3)(const void *, int *);
typedef void (*CutePlaneGeometryCall4)(const void *, int *);
typedef void (*CutePlaneGeometryCall5)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CutePlaneGeometryCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CutePlaneGeometryCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePlaneGeometryCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePlaneGeometryCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePlaneGeometryCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePlaneGeometryCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePlaneGeometryCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CutePlaneGeometry : public PlaneGeometry {
public:
  using PlaneGeometry::PlaneGeometry;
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
      CutePlaneGeometryCall0 call = reinterpret_cast<CutePlaneGeometryCall0>(taken[0]);
      void * given = call(this, node, &handled);
      if (handled) return static_cast<QSSGRenderGraphObject *>(given);
    }
    return QQuick3DGeometry::updateSpatialNode(node);
  }

  //  void QQuick3DGeometry::markAllDirty()
  void markAllDirty() override {
    if (taken[1]) {
      int handled = 0;
      CutePlaneGeometryCall1 call = reinterpret_cast<CutePlaneGeometryCall1>(taken[1]);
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
      CutePlaneGeometryCall2 call = reinterpret_cast<CutePlaneGeometryCall2>(taken[2]);
      call(this, static_cast<int>(a0), &a1, &handled);
      if (handled) return;
    }
    QQuick3DObject::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[3]) {
      int handled = 0;
      CutePlaneGeometryCall3 call = reinterpret_cast<CutePlaneGeometryCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::componentComplete()
  void componentComplete() override {
    if (taken[4]) {
      int handled = 0;
      CutePlaneGeometryCall4 call = reinterpret_cast<CutePlaneGeometryCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::componentComplete();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[5]) {
      int handled = 0;
      CutePlaneGeometryCall5 call = reinterpret_cast<CutePlaneGeometryCall5>(taken[5]);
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
      CutePlaneGeometryCall6 call = reinterpret_cast<CutePlaneGeometryCall6>(taken[6]);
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
      CutePlaneGeometryCall7 call = reinterpret_cast<CutePlaneGeometryCall7>(taken[7]);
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
      CutePlaneGeometryCall8 call = reinterpret_cast<CutePlaneGeometryCall8>(taken[8]);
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
      CutePlaneGeometryCall9 call = reinterpret_cast<CutePlaneGeometryCall9>(taken[9]);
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
      CutePlaneGeometryCall10 call = reinterpret_cast<CutePlaneGeometryCall10>(taken[10]);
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
      CutePlaneGeometryCall11 call = reinterpret_cast<CutePlaneGeometryCall11>(taken[11]);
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
      CutePlaneGeometryCall12 call = reinterpret_cast<CutePlaneGeometryCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : PlaneGeometry::metaObject();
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
    return PlaneGeometry::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *PlaneGeometry::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13PlaneGeometry10metaObjectEv(
    const PlaneGeometry *self) {
  return self->metaObject();
}

//  void *PlaneGeometry::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13PlaneGeometry11qt_metacastEPKc(
    PlaneGeometry *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int PlaneGeometry::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13PlaneGeometry11qt_metacallEN11QMetaObject4CallEiPPv(
    PlaneGeometry *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString PlaneGeometry::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13PlaneGeometry2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(PlaneGeometry::tr(s, c, n));
}

//  PlaneGeometry::PlaneGeometry(QQuick3DObject *parent)
extern "C" Q_DECL_EXPORT
PlaneGeometry *ritual_ZN13PlaneGeometryC1EP14QQuick3DObject(
    QQuick3DObject *parent) {
  return new CutePlaneGeometry(parent);
}

//  PlaneGeometry::~PlaneGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometryD1Ev(PlaneGeometry *self) {
  delete self;
}

//  float PlaneGeometry::width() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13PlaneGeometry5widthEv(const PlaneGeometry *self) {
  return self->width();
}

//  void PlaneGeometry::setWidth(float newWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry8setWidthEf(
    PlaneGeometry *self,
    float newWidth) {
  self->setWidth(newWidth);
}

//  float PlaneGeometry::height() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13PlaneGeometry6heightEv(const PlaneGeometry *self) {
  return self->height();
}

//  void PlaneGeometry::setHeight(float newHeight)
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry9setHeightEf(
    PlaneGeometry *self,
    float newHeight) {
  self->setHeight(newHeight);
}

//  QSize PlaneGeometry::meshResolution() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK13PlaneGeometry14meshResolutionEv(
    const PlaneGeometry *self) {
  return new QSize(self->meshResolution());
}

//  void PlaneGeometry::setMeshResolution(const QSize &newMeshResolution)
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry17setMeshResolutionERK5QSize(
    PlaneGeometry *self,
    const QSize *newMeshResolution) {
  self->setMeshResolution(*newMeshResolution);
}

//  Plane PlaneGeometry::plane() const
extern "C" Q_DECL_EXPORT
PlaneGeometry::Plane ritual_ZNK13PlaneGeometry5planeEv(
    const PlaneGeometry *self) {
  return self->plane();
}

//  void PlaneGeometry::setPlane(Plane newPlane)
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry8setPlaneENS_5PlaneE(
    PlaneGeometry *self,
    PlaneGeometry::Plane newPlane) {
  self->setPlane(newPlane);
}

//  bool PlaneGeometry::mirrored() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13PlaneGeometry8mirroredEv(const PlaneGeometry *self) {
  return self->mirrored();
}

//  void PlaneGeometry::setMirrored(bool newMirrored)
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry11setMirroredEb(
    PlaneGeometry *self,
    bool newMirrored) {
  self->setMirrored(newMirrored);
}

//  bool PlaneGeometry::asynchronous() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13PlaneGeometry12asynchronousEv(const PlaneGeometry *self) {
  return self->asynchronous();
}

//  void PlaneGeometry::setAsynchronous(bool newAsynchronous)
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry15setAsynchronousEb(
    PlaneGeometry *self,
    bool newAsynchronous) {
  self->setAsynchronous(newAsynchronous);
}

//  Status PlaneGeometry::status() const
extern "C" Q_DECL_EXPORT
PlaneGeometry::Status ritual_ZNK13PlaneGeometry6statusEv(
    const PlaneGeometry *self) {
  return self->status();
}

//  bool PlaneGeometry::reversed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13PlaneGeometry8reversedEv(const PlaneGeometry *self) {
  return self->reversed();
}

//  void PlaneGeometry::setReversed(bool newReversed)
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry11setReversedEb(
    PlaneGeometry *self,
    bool newReversed) {
  self->setReversed(newReversed);
}

//  void PlaneGeometry::doUpdateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry16doUpdateGeometryEv(PlaneGeometry *self) {
  self->doUpdateGeometry();
}

//  void PlaneGeometry::requestFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry15requestFinishedEv(PlaneGeometry *self) {
  self->requestFinished();
}

//  void PlaneGeometry::widthChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry12widthChangedEv(PlaneGeometry *self) {
  self->widthChanged();
}

//  void PlaneGeometry::heightChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry13heightChangedEv(PlaneGeometry *self) {
  self->heightChanged();
}

//  void PlaneGeometry::meshResolutionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry21meshResolutionChangedEv(PlaneGeometry *self) {
  self->meshResolutionChanged();
}

//  void PlaneGeometry::planeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry12planeChangedEv(PlaneGeometry *self) {
  self->planeChanged();
}

//  void PlaneGeometry::mirroredChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry15mirroredChangedEv(PlaneGeometry *self) {
  self->mirroredChanged();
}

//  void PlaneGeometry::asynchronousChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry19asynchronousChangedEv(PlaneGeometry *self) {
  self->asynchronousChanged();
}

//  void PlaneGeometry::statusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry13statusChangedEv(PlaneGeometry *self) {
  self->statusChanged();
}

//  void PlaneGeometry::reversedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry15reversedChangedEv(PlaneGeometry *self) {
  self->reversedChanged();
}

//  void PlaneGeometry::scheduleGeometryUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry22scheduleGeometryUpdateEv(
    PlaneGeometry *self) {
  self->scheduleGeometryUpdate();
}

//  void PlaneGeometry::updateGeometry(const GeometryData &geometryData)
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry14updateGeometryERKNS_12GeometryDataE(
    PlaneGeometry *self,
    const PlaneGeometry::GeometryData *geometryData) {
  self->updateGeometry(*geometryData);
}

//  PlaneGeometry::GeometryData PlaneGeometry::generatePlaneGeometry(float
//      width, float height, QSize meshResolution, Plane plane, bool
//      reversed, bool mirrored)
extern "C" Q_DECL_EXPORT
PlaneGeometry::GeometryData *ritual_ZN13PlaneGeometry21generatePlaneGeometryEff5QSizeNS_5PlaneEbb(
    float width,
    float height,
    const QSize *meshResolution,
    PlaneGeometry::Plane plane,
    bool reversed,
    bool mirrored) {
  return new PlaneGeometry::GeometryData(
      PlaneGeometry::generatePlaneGeometry(
          width,
          height,
          *meshResolution,
          plane,
          reversed,
          mirrored));
}

#if QT_CONFIG(concurrent)
//  void PlaneGeometry::generatePlaneGeometryAsync(QPromise<PlaneGeometry::Ge
//      ometryData> &promise, float width, float height, QSize
//      meshResolution, Plane plane, bool reversed, bool mirrored)
extern "C" Q_DECL_EXPORT
void ritual_ZN13PlaneGeometry26generatePlaneGeometryAsyncER8QPromiseINS_12GeometryDataEEff5QSizeNS_5PlaneEbb(
    QPromise<PlaneGeometry::GeometryData> *promise,
    float width,
    float height,
    const QSize *meshResolution,
    PlaneGeometry::Plane plane,
    bool reversed,
    bool mirrored) {
  PlaneGeometry::generatePlaneGeometryAsync(
      *promise,
      width,
      height,
      *meshResolution,
      plane,
      reversed,
      mirrored);
}
#endif  // QT_CONFIG(concurrent)

//  a Python function taken by a CutePlaneGeometry, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_PlaneGeometry(
    PlaneGeometry *self,
    const char *key,
    void *call) {
  return static_cast<CutePlaneGeometry *>(self)->take(key, call);
}

//  the method list moc wrote for PlaneGeometry, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_PlaneGeometry() {
  return &PlaneGeometry::staticMetaObject;
}

//  a PlaneGeometry::GeometryData a ritual of PlaneGeometry gave
extern "C" Q_DECL_EXPORT
void ritual_drop_PlaneGeometry__PlaneGeometry_GeometryData(
    PlaneGeometry::GeometryData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member float PlaneGeometry::m_width
extern "C" Q_DECL_EXPORT
float ritual_get_13PlaneGeometry7m_width(PlaneGeometry *self) {
  return self->m_width;
}

//  writes the data member float PlaneGeometry::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_13PlaneGeometry7m_width(PlaneGeometry *self, float value) {
  self->m_width = value;
}

//  reads the data member float PlaneGeometry::m_height
extern "C" Q_DECL_EXPORT
float ritual_get_13PlaneGeometry8m_height(PlaneGeometry *self) {
  return self->m_height;
}

//  writes the data member float PlaneGeometry::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_13PlaneGeometry8m_height(PlaneGeometry *self, float value) {
  self->m_height = value;
}

//  reads the data member QSize PlaneGeometry::m_meshResolution
extern "C" Q_DECL_EXPORT
QSize *ritual_get_13PlaneGeometry16m_meshResolution(PlaneGeometry *self) {
  return &self->m_meshResolution;
}

//  writes the data member QSize PlaneGeometry::m_meshResolution
extern "C" Q_DECL_EXPORT
void ritual_set_13PlaneGeometry16m_meshResolution(
    PlaneGeometry *self,
    const QSize *value) {
  self->m_meshResolution = *value;
}

//  reads the data member Plane PlaneGeometry::m_plane
extern "C" Q_DECL_EXPORT
PlaneGeometry::Plane ritual_get_13PlaneGeometry7m_plane(
    PlaneGeometry *self) {
  return self->m_plane;
}

//  writes the data member Plane PlaneGeometry::m_plane
extern "C" Q_DECL_EXPORT
void ritual_set_13PlaneGeometry7m_plane(
    PlaneGeometry *self,
    PlaneGeometry::Plane value) {
  self->m_plane = value;
}

//  reads the data member bool PlaneGeometry::m_reversed
extern "C" Q_DECL_EXPORT
bool ritual_get_13PlaneGeometry10m_reversed(PlaneGeometry *self) {
  return self->m_reversed;
}

//  writes the data member bool PlaneGeometry::m_reversed
extern "C" Q_DECL_EXPORT
void ritual_set_13PlaneGeometry10m_reversed(
    PlaneGeometry *self,
    bool value) {
  self->m_reversed = value;
}

//  reads the data member bool PlaneGeometry::m_mirrored
extern "C" Q_DECL_EXPORT
bool ritual_get_13PlaneGeometry10m_mirrored(PlaneGeometry *self) {
  return self->m_mirrored;
}

//  writes the data member bool PlaneGeometry::m_mirrored
extern "C" Q_DECL_EXPORT
void ritual_set_13PlaneGeometry10m_mirrored(
    PlaneGeometry *self,
    bool value) {
  self->m_mirrored = value;
}

//  reads the data member bool PlaneGeometry::m_asynchronous
extern "C" Q_DECL_EXPORT
bool ritual_get_13PlaneGeometry14m_asynchronous(PlaneGeometry *self) {
  return self->m_asynchronous;
}

//  writes the data member bool PlaneGeometry::m_asynchronous
extern "C" Q_DECL_EXPORT
void ritual_set_13PlaneGeometry14m_asynchronous(
    PlaneGeometry *self,
    bool value) {
  self->m_asynchronous = value;
}

//  reads the data member Status PlaneGeometry::m_status
extern "C" Q_DECL_EXPORT
PlaneGeometry::Status ritual_get_13PlaneGeometry8m_status(
    PlaneGeometry *self) {
  return self->m_status;
}

//  writes the data member Status PlaneGeometry::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_13PlaneGeometry8m_status(
    PlaneGeometry *self,
    PlaneGeometry::Status value) {
  self->m_status = value;
}

//  reads the data member bool PlaneGeometry::m_geometryUpdateRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_13PlaneGeometry25m_geometryUpdateRequested(
    PlaneGeometry *self) {
  return self->m_geometryUpdateRequested;
}

//  writes the data member bool PlaneGeometry::m_geometryUpdateRequested
extern "C" Q_DECL_EXPORT
void ritual_set_13PlaneGeometry25m_geometryUpdateRequested(
    PlaneGeometry *self,
    bool value) {
  self->m_geometryUpdateRequested = value;
}

//  reads the data member bool PlaneGeometry::m_pendingAsyncUpdate
extern "C" Q_DECL_EXPORT
bool ritual_get_13PlaneGeometry20m_pendingAsyncUpdate(PlaneGeometry *self) {
  return self->m_pendingAsyncUpdate;
}

//  writes the data member bool PlaneGeometry::m_pendingAsyncUpdate
extern "C" Q_DECL_EXPORT
void ritual_set_13PlaneGeometry20m_pendingAsyncUpdate(
    PlaneGeometry *self,
    bool value) {
  self->m_pendingAsyncUpdate = value;
}
