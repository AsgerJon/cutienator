//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qabstractraycaster.h, Qt 6.12.0. Changes made here are lost,
//  save 'cuteCanPick' with 'CutePickLook', written by hand on 2026-12-23,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <Qt3DRender/qabstractraycaster.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <Qt3DRender/Qt3DRender>
#include <QtCore/QList>
#include <Qt3DCore/qaspectengine.h>
#include <Qt3DCore/private/qnode_p.h>
#include <Qt3DCore/private/qscene_p.h>
#include <Qt3DRender/qrenderaspect.h>
#include <Qt3DRender/private/qrenderaspect_p.h>
#include <Qt3DRender/private/raycastingjob_p.h>

//  Whether 'pick' of a ray caster has what it reads: a scene with an engine,
//  which it has once an entity above it is the root of one, and a frame
//  graph, which the engine reads a frame later. Qt reads through all of it
//  without a look, and answers with no hits where the engine has nothing
//  that renders.
struct CutePickLook : Qt3DRender::Render::AbstractPickingJob {
  static bool isReady(const Qt3DRender::Render::AbstractPickingJob *job) {
    return job->*(&CutePickLook::m_node)
        && job->*(&CutePickLook::m_manager)
        && job->*(&CutePickLook::m_frameGraphRoot)
        && job->*(&CutePickLook::m_renderSettings);
  }
};

bool cuteCanPick(Qt3DRender::QAbstractRayCaster *caster) {
  const Qt3DCore::QScene *const scene =
      Qt3DCore::QNodePrivate::get(caster)->scene();
  if (!scene || !scene->engine())
    return false;
  const auto aspects = scene->engine()->aspects();
  for (Qt3DCore::QAbstractAspect *aspect : aspects) {
    if (auto *own = qobject_cast<Qt3DRender::QRenderAspect *>(aspect)) {
      const auto &job =
          Qt3DRender::QRenderAspectPrivate::get(own)->m_rayCastingJob;
      return job && CutePickLook::isReady(job.data());
    }
  }
  return true;
}

//  A Qt3DRender::QAbstractRayCaster that Python can take functions over in. Every Qt3DRender::QAbstractRayCaster
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QAbstractRayCasterCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QAbstractRayCasterCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QAbstractRayCasterCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QAbstractRayCasterCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QAbstractRayCasterCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QAbstractRayCasterCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QAbstractRayCasterCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QAbstractRayCaster : public Qt3DRender::QAbstractRayCaster {
public:
  using Qt3DRender::QAbstractRayCaster::QAbstractRayCaster;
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
      CuteQt3DRender_QAbstractRayCasterCall0 call = reinterpret_cast<CuteQt3DRender_QAbstractRayCasterCall0>(taken[0]);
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
      CuteQt3DRender_QAbstractRayCasterCall1 call = reinterpret_cast<CuteQt3DRender_QAbstractRayCasterCall1>(taken[1]);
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
      CuteQt3DRender_QAbstractRayCasterCall2 call = reinterpret_cast<CuteQt3DRender_QAbstractRayCasterCall2>(taken[2]);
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
      CuteQt3DRender_QAbstractRayCasterCall3 call = reinterpret_cast<CuteQt3DRender_QAbstractRayCasterCall3>(taken[3]);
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
      CuteQt3DRender_QAbstractRayCasterCall4 call = reinterpret_cast<CuteQt3DRender_QAbstractRayCasterCall4>(taken[4]);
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
      CuteQt3DRender_QAbstractRayCasterCall5 call = reinterpret_cast<CuteQt3DRender_QAbstractRayCasterCall5>(taken[5]);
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
      CuteQt3DRender_QAbstractRayCasterCall6 call = reinterpret_cast<CuteQt3DRender_QAbstractRayCasterCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QAbstractRayCaster::metaObject();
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
    return Qt3DRender::QAbstractRayCaster::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QAbstractRayCaster::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender18QAbstractRayCaster10metaObjectEv(
    const Qt3DRender::QAbstractRayCaster *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QAbstractRayCaster::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender18QAbstractRayCaster11qt_metacastEPKc(
    Qt3DRender::QAbstractRayCaster *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QAbstractRayCaster::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender18QAbstractRayCaster11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QAbstractRayCaster *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QAbstractRayCaster::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender18QAbstractRayCaster2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QAbstractRayCaster::tr(s, c, n));
}

//  Qt3DRender::QAbstractRayCaster::QAbstractRayCaster(QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractRayCaster *ritual_ZN10Qt3DRender18QAbstractRayCasterC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QAbstractRayCaster(parent);
}

//  Qt3DRender::QAbstractRayCaster::~QAbstractRayCaster()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QAbstractRayCasterD1Ev(
    Qt3DRender::QAbstractRayCaster *self) {
  delete self;
}

//  RunMode Qt3DRender::QAbstractRayCaster::runMode() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractRayCaster::RunMode ritual_ZNK10Qt3DRender18QAbstractRayCaster7runModeEv(
    const Qt3DRender::QAbstractRayCaster *self) {
  return self->runMode();
}

//  FilterMode Qt3DRender::QAbstractRayCaster::filterMode() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractRayCaster::FilterMode ritual_ZNK10Qt3DRender18QAbstractRayCaster10filterModeEv(
    const Qt3DRender::QAbstractRayCaster *self) {
  return self->filterMode();
}

//  Hits Qt3DRender::QAbstractRayCaster::hits() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractRayCaster::Hits *ritual_ZNK10Qt3DRender18QAbstractRayCaster4hitsEv(
    const Qt3DRender::QAbstractRayCaster *self) {
  return new Qt3DRender::QAbstractRayCaster::Hits(self->hits());
}

//  void Qt3DRender::QAbstractRayCaster::addLayer(QLayer *layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QAbstractRayCaster8addLayerEPNS_6QLayerE(
    Qt3DRender::QAbstractRayCaster *self,
    Qt3DRender::QLayer *layer) {
  self->addLayer(layer);
}

//  void Qt3DRender::QAbstractRayCaster::removeLayer(QLayer *layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QAbstractRayCaster11removeLayerEPNS_6QLayerE(
    Qt3DRender::QAbstractRayCaster *self,
    Qt3DRender::QLayer *layer) {
  self->removeLayer(layer);
}

//  QList<QLayer *> Qt3DRender::QAbstractRayCaster::layers() const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QLayer *> *ritual_ZNK10Qt3DRender18QAbstractRayCaster6layersEv(
    const Qt3DRender::QAbstractRayCaster *self) {
  return new QList<Qt3DRender::QLayer *>(self->layers());
}

//  void Qt3DRender::QAbstractRayCaster::setRunMode(RunMode runMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QAbstractRayCaster10setRunModeENS0_7RunModeE(
    Qt3DRender::QAbstractRayCaster *self,
    Qt3DRender::QAbstractRayCaster::RunMode runMode) {
  self->setRunMode(runMode);
}

//  void Qt3DRender::QAbstractRayCaster::setFilterMode(FilterMode filterMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QAbstractRayCaster13setFilterModeENS0_10FilterModeE(
    Qt3DRender::QAbstractRayCaster *self,
    Qt3DRender::QAbstractRayCaster::FilterMode filterMode) {
  self->setFilterMode(filterMode);
}

//  void Qt3DRender::QAbstractRayCaster::runModeChanged(Qt3DRender::QAbstract
//      RayCaster::RunMode runMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QAbstractRayCaster14runModeChangedENS0_7RunModeE(
    Qt3DRender::QAbstractRayCaster *self,
    Qt3DRender::QAbstractRayCaster::RunMode runMode) {
  self->runModeChanged(runMode);
}

//  void Qt3DRender::QAbstractRayCaster::hitsChanged(const
//      Qt3DRender::QAbstractRayCaster::Hits &hits)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QAbstractRayCaster11hitsChangedERK5QListINS_13QRayCasterHitEE(
    Qt3DRender::QAbstractRayCaster *self,
    const Qt3DRender::QAbstractRayCaster::Hits *hits) {
  self->hitsChanged(*hits);
}

//  void Qt3DRender::QAbstractRayCaster::filterModeChanged(Qt3DRender::QAbstr
//      actRayCaster::FilterMode filterMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QAbstractRayCaster17filterModeChangedENS0_10FilterModeE(
    Qt3DRender::QAbstractRayCaster *self,
    Qt3DRender::QAbstractRayCaster::FilterMode filterMode) {
  self->filterModeChanged(filterMode);
}




//  a Python function taken by a CuteQt3DRender_QAbstractRayCaster, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QAbstractRayCaster(
    Qt3DRender::QAbstractRayCaster *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QAbstractRayCaster *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QAbstractRayCaster, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QAbstractRayCaster() {
  return &Qt3DRender::QAbstractRayCaster::staticMetaObject;
}

//  a Qt3DRender::QAbstractRayCaster::Hits a ritual of
//      Qt3DRender::QAbstractRayCaster gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QAbstractRayCaster__Qt3DRender_QAbstractRayCaster_Hits(
    Qt3DRender::QAbstractRayCaster::Hits *self) {
  delete self;
}

//  a QList<Qt3DRender::QLayer *> a ritual of Qt3DRender::QAbstractRayCaster
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QAbstractRayCaster__QList_Qt3DRender_QLayer(
    QList<Qt3DRender::QLayer *> *self) {
  delete self;
}
