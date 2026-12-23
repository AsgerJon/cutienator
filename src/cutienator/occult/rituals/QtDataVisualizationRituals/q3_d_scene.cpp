//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/q3dscene.h, Qt 6.12.0. Changes made here are lost,
//  save the look at some properties ('cuteChecked'), written by hand on
//  2026-12-23, and what the constructor, 'setActiveCamera' and
//  'setActiveLight' do beside Qt's own, written by hand on 2026-12-23, and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtDataVisualization/q3dscene.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtDataVisualization/q3dcamera.h>
#include <QtDataVisualization/q3dlight.h>

//  By hand on 2026-12-23 (the ledger's P251): a graph draws by the address of
//  a camera or a light that is gone. The scene gets one as it was made with.
static void cuteFollowCamera(Q3DScene *self, Q3DCamera *camera) {
  if (camera)
    QObject::connect(
        camera, &QObject::destroyed, self,
        [self, camera] {
          if (self->activeCamera() == camera)
            self->setActiveCamera(new Q3DCamera(self));
        },
        Qt::DirectConnection);
}

static void cuteFollowLight(Q3DScene *self, Q3DLight *light) {
  if (light)
    QObject::connect(
        light, &QObject::destroyed, self,
        [self, light] {
          if (self->activeLight() == light)
            self->setActiveLight(new Q3DLight(self));
        },
        Qt::DirectConnection);
}

//  A Q3DScene that Python can take functions over in. Every Q3DScene
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQ3DSceneCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQ3DSceneCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DSceneCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DSceneCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DSceneCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DSceneCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DSceneCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQ3DScene : public Q3DScene {
public:
  using Q3DScene::Q3DScene;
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
      CuteQ3DSceneCall0 cuteCall = reinterpret_cast<CuteQ3DSceneCall0>(taken[0]);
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
      CuteQ3DSceneCall1 cuteCall = reinterpret_cast<CuteQ3DSceneCall1>(taken[1]);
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
      CuteQ3DSceneCall2 cuteCall = reinterpret_cast<CuteQ3DSceneCall2>(taken[2]);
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
      CuteQ3DSceneCall3 cuteCall = reinterpret_cast<CuteQ3DSceneCall3>(taken[3]);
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
      CuteQ3DSceneCall4 cuteCall = reinterpret_cast<CuteQ3DSceneCall4>(taken[4]);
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
      CuteQ3DSceneCall5 cuteCall = reinterpret_cast<CuteQ3DSceneCall5>(taken[5]);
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
      CuteQ3DSceneCall6 cuteCall = reinterpret_cast<CuteQ3DSceneCall6>(taken[6]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : Q3DScene::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
                       cuteArguments))
      return -1;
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
    return Q3DScene::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Q3DScene::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8Q3DScene10metaObjectEv(const Q3DScene *self) {
  return self->metaObject();
}

//  void *Q3DScene::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8Q3DScene11qt_metacastEPKc(Q3DScene *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int Q3DScene::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8Q3DScene11qt_metacallEN11QMetaObject4CallEiPPv(
    Q3DScene *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Q3DScene::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8Q3DScene2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(Q3DScene::tr(s, c, n));
}

//  Q3DScene::Q3DScene(QObject *parent)
extern "C" Q_DECL_EXPORT
Q3DScene *ritual_ZN8Q3DSceneC1EP7QObject(QObject *parent) {
  auto *const made = new CuteQ3DScene(parent);
  cuteFollowCamera(made, made->activeCamera());
  cuteFollowLight(made, made->activeLight());
  return made;
}

//  Q3DScene::~Q3DScene()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DSceneD1Ev(Q3DScene *self) {
  delete self;
}

//  QRect Q3DScene::viewport() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK8Q3DScene8viewportEv(const Q3DScene *self) {
  return new QRect(self->viewport());
}

//  QRect Q3DScene::primarySubViewport() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK8Q3DScene18primarySubViewportEv(const Q3DScene *self) {
  return new QRect(self->primarySubViewport());
}

//  void Q3DScene::setPrimarySubViewport(const QRect &primarySubViewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene21setPrimarySubViewportERK5QRect(
    Q3DScene *self,
    const QRect *primarySubViewport) {
  self->setPrimarySubViewport(*primarySubViewport);
}

//  bool Q3DScene::isPointInPrimarySubView(const QPoint &point)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8Q3DScene23isPointInPrimarySubViewERK6QPoint(
    Q3DScene *self,
    const QPoint *point) {
  return self->isPointInPrimarySubView(*point);
}

//  QRect Q3DScene::secondarySubViewport() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK8Q3DScene20secondarySubViewportEv(const Q3DScene *self) {
  return new QRect(self->secondarySubViewport());
}

//  void Q3DScene::setSecondarySubViewport(const QRect &secondarySubViewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene23setSecondarySubViewportERK5QRect(
    Q3DScene *self,
    const QRect *secondarySubViewport) {
  self->setSecondarySubViewport(*secondarySubViewport);
}

//  bool Q3DScene::isPointInSecondarySubView(const QPoint &point)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8Q3DScene25isPointInSecondarySubViewERK6QPoint(
    Q3DScene *self,
    const QPoint *point) {
  return self->isPointInSecondarySubView(*point);
}

//  void Q3DScene::setSelectionQueryPosition(const QPoint &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene25setSelectionQueryPositionERK6QPoint(
    Q3DScene *self,
    const QPoint *point) {
  self->setSelectionQueryPosition(*point);
}

//  QPoint Q3DScene::selectionQueryPosition() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK8Q3DScene22selectionQueryPositionEv(const Q3DScene *self) {
  return new QPoint(self->selectionQueryPosition());
}

//  QPoint Q3DScene::invalidSelectionPoint()
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZN8Q3DScene21invalidSelectionPointEv() {
  return new QPoint(Q3DScene::invalidSelectionPoint());
}

//  void Q3DScene::setGraphPositionQuery(const QPoint &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene21setGraphPositionQueryERK6QPoint(
    Q3DScene *self,
    const QPoint *point) {
  self->setGraphPositionQuery(*point);
}

//  QPoint Q3DScene::graphPositionQuery() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK8Q3DScene18graphPositionQueryEv(const Q3DScene *self) {
  return new QPoint(self->graphPositionQuery());
}

//  void Q3DScene::setSlicingActive(bool isSlicing)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene16setSlicingActiveEb(Q3DScene *self, bool isSlicing) {
  self->setSlicingActive(isSlicing);
}

//  bool Q3DScene::isSlicingActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Q3DScene15isSlicingActiveEv(const Q3DScene *self) {
  return self->isSlicingActive();
}

//  void Q3DScene::setSecondarySubviewOnTop(bool isSecondaryOnTop)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene24setSecondarySubviewOnTopEb(
    Q3DScene *self,
    bool isSecondaryOnTop) {
  self->setSecondarySubviewOnTop(isSecondaryOnTop);
}

//  bool Q3DScene::isSecondarySubviewOnTop() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Q3DScene23isSecondarySubviewOnTopEv(const Q3DScene *self) {
  return self->isSecondarySubviewOnTop();
}

//  Q3DCamera *Q3DScene::activeCamera() const
extern "C" Q_DECL_EXPORT
Q3DCamera *ritual_ZNK8Q3DScene12activeCameraEv(const Q3DScene *self) {
  return self->activeCamera();
}

//  void Q3DScene::setActiveCamera(Q3DCamera *camera)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene15setActiveCameraEP9Q3DCamera(
    Q3DScene *self,
    Q3DCamera *camera) {
  self->setActiveCamera(camera);
  cuteFollowCamera(self, camera);
}

//  Q3DLight *Q3DScene::activeLight() const
extern "C" Q_DECL_EXPORT
Q3DLight *ritual_ZNK8Q3DScene11activeLightEv(const Q3DScene *self) {
  return self->activeLight();
}

//  void Q3DScene::setActiveLight(Q3DLight *light)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene14setActiveLightEP8Q3DLight(
    Q3DScene *self,
    Q3DLight *light) {
  self->setActiveLight(light);
  cuteFollowLight(self, light);
}

//  float Q3DScene::devicePixelRatio() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK8Q3DScene16devicePixelRatioEv(const Q3DScene *self) {
  return self->devicePixelRatio();
}

//  void Q3DScene::setDevicePixelRatio(float pixelRatio)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene19setDevicePixelRatioEf(
    Q3DScene *self,
    float pixelRatio) {
  self->setDevicePixelRatio(pixelRatio);
}

//  void Q3DScene::viewportChanged(const QRect &viewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene15viewportChangedERK5QRect(
    Q3DScene *self,
    const QRect *viewport) {
  self->viewportChanged(*viewport);
}

//  void Q3DScene::primarySubViewportChanged(const QRect &subViewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene25primarySubViewportChangedERK5QRect(
    Q3DScene *self,
    const QRect *subViewport) {
  self->primarySubViewportChanged(*subViewport);
}

//  void Q3DScene::secondarySubViewportChanged(const QRect &subViewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene27secondarySubViewportChangedERK5QRect(
    Q3DScene *self,
    const QRect *subViewport) {
  self->secondarySubViewportChanged(*subViewport);
}

//  void Q3DScene::secondarySubviewOnTopChanged(bool isSecondaryOnTop)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene28secondarySubviewOnTopChangedEb(
    Q3DScene *self,
    bool isSecondaryOnTop) {
  self->secondarySubviewOnTopChanged(isSecondaryOnTop);
}

//  void Q3DScene::slicingActiveChanged(bool isSlicingActive)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene20slicingActiveChangedEb(
    Q3DScene *self,
    bool isSlicingActive) {
  self->slicingActiveChanged(isSlicingActive);
}

//  void Q3DScene::activeCameraChanged(Q3DCamera *camera)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene19activeCameraChangedEP9Q3DCamera(
    Q3DScene *self,
    Q3DCamera *camera) {
  self->activeCameraChanged(camera);
}

//  void Q3DScene::activeLightChanged(Q3DLight *light)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene18activeLightChangedEP8Q3DLight(
    Q3DScene *self,
    Q3DLight *light) {
  self->activeLightChanged(light);
}

//  void Q3DScene::devicePixelRatioChanged(float pixelRatio)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene23devicePixelRatioChangedEf(
    Q3DScene *self,
    float pixelRatio) {
  self->devicePixelRatioChanged(pixelRatio);
}

//  void Q3DScene::selectionQueryPositionChanged(const QPoint &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene29selectionQueryPositionChangedERK6QPoint(
    Q3DScene *self,
    const QPoint *position) {
  self->selectionQueryPositionChanged(*position);
}

//  void Q3DScene::graphPositionQueryChanged(const QPoint &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Q3DScene25graphPositionQueryChangedERK6QPoint(
    Q3DScene *self,
    const QPoint *position) {
  self->graphPositionQueryChanged(*position);
}

//  a Python function taken by a CuteQ3DScene, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_Q3DScene(Q3DScene *self, const char *key, void *call) {
  return static_cast<CuteQ3DScene *>(self)->take(key, call);
}

//  the method list moc wrote for Q3DScene, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Q3DScene() {
  return &Q3DScene::staticMetaObject;
}
