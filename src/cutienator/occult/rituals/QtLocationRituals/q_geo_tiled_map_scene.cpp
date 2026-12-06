//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeotiledmapscene_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qgeotiledmapscene_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qgeocameradata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qgeotilespec_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QSharedPointer>
#include <QtCore/QSet>

//  A QGeoTiledMapScene that Python can take functions over in. Every QGeoTiledMapScene
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGeoTiledMapSceneCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGeoTiledMapSceneCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMapSceneCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMapSceneCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMapSceneCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMapSceneCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMapSceneCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGeoTiledMapScene : public QGeoTiledMapScene {
public:
  using QGeoTiledMapScene::QGeoTiledMapScene;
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
      CuteQGeoTiledMapSceneCall0 call = reinterpret_cast<CuteQGeoTiledMapSceneCall0>(taken[0]);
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
      CuteQGeoTiledMapSceneCall1 call = reinterpret_cast<CuteQGeoTiledMapSceneCall1>(taken[1]);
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
      CuteQGeoTiledMapSceneCall2 call = reinterpret_cast<CuteQGeoTiledMapSceneCall2>(taken[2]);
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
      CuteQGeoTiledMapSceneCall3 call = reinterpret_cast<CuteQGeoTiledMapSceneCall3>(taken[3]);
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
      CuteQGeoTiledMapSceneCall4 call = reinterpret_cast<CuteQGeoTiledMapSceneCall4>(taken[4]);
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
      CuteQGeoTiledMapSceneCall5 call = reinterpret_cast<CuteQGeoTiledMapSceneCall5>(taken[5]);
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
      CuteQGeoTiledMapSceneCall6 call = reinterpret_cast<CuteQGeoTiledMapSceneCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QGeoTiledMapScene::metaObject();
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
    return QGeoTiledMapScene::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGeoTiledMapScene::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QGeoTiledMapScene10metaObjectEv(
    const QGeoTiledMapScene *self) {
  return self->metaObject();
}

//  void *QGeoTiledMapScene::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QGeoTiledMapScene11qt_metacastEPKc(
    QGeoTiledMapScene *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGeoTiledMapScene::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QGeoTiledMapScene11qt_metacallEN11QMetaObject4CallEiPPv(
    QGeoTiledMapScene *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGeoTiledMapScene::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QGeoTiledMapScene2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGeoTiledMapScene::tr(s, c, n));
}

//  QGeoTiledMapScenePrivate *QGeoTiledMapScene::d_func()
extern "C" Q_DECL_EXPORT
QGeoTiledMapScenePrivate *ritual_ZN17QGeoTiledMapScene6d_funcEv(
    QGeoTiledMapScene *self) {
  return self->d_func();
}

//  const QGeoTiledMapScenePrivate *QGeoTiledMapScene::d_func() const
extern "C" Q_DECL_EXPORT
const QGeoTiledMapScenePrivate *ritual_ZNK17QGeoTiledMapScene6d_funcEv(
    const QGeoTiledMapScene *self) {
  return self->d_func();
}

//  QGeoTiledMapScene::QGeoTiledMapScene(QObject *parent)
extern "C" Q_DECL_EXPORT
QGeoTiledMapScene *ritual_ZN17QGeoTiledMapSceneC1EP7QObject(
    QObject *parent) {
  return new CuteQGeoTiledMapScene(parent);
}

//  QGeoTiledMapScene::~QGeoTiledMapScene()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapSceneD1Ev(QGeoTiledMapScene *self) {
  delete self;
}

//  void QGeoTiledMapScene::setScreenSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapScene13setScreenSizeERK5QSize(
    QGeoTiledMapScene *self,
    const QSize *size) {
  self->setScreenSize(*size);
}

//  void QGeoTiledMapScene::setTileSize(int tileSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapScene11setTileSizeEi(
    QGeoTiledMapScene *self,
    int tileSize) {
  self->setTileSize(tileSize);
}

//  void QGeoTiledMapScene::setCameraData(const QGeoCameraData &cameraData)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapScene13setCameraDataERK14QGeoCameraData(
    QGeoTiledMapScene *self,
    const QGeoCameraData *cameraData) {
  self->setCameraData(*cameraData);
}

//  void QGeoTiledMapScene::setVisibleArea(const QRectF &visibleArea)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapScene14setVisibleAreaERK6QRectF(
    QGeoTiledMapScene *self,
    const QRectF *visibleArea) {
  self->setVisibleArea(*visibleArea);
}

//  void QGeoTiledMapScene::setVisibleTiles(const QSet<QGeoTileSpec> &tiles)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapScene15setVisibleTilesERK4QSetI12QGeoTileSpecE(
    QGeoTiledMapScene *self,
    const QSet<QGeoTileSpec> *tiles) {
  self->setVisibleTiles(*tiles);
}

//  const QSet<QGeoTileSpec> &QGeoTiledMapScene::visibleTiles() const
extern "C" Q_DECL_EXPORT
const QSet<QGeoTileSpec> *ritual_ZNK17QGeoTiledMapScene12visibleTilesEv(
    const QGeoTiledMapScene *self) {
  return &(self->visibleTiles());
}

//  void QGeoTiledMapScene::addTile(const QGeoTileSpec &spec,
//      QSharedPointer<QGeoTileTexture> texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapScene7addTileERK12QGeoTileSpec14QSharedPointerI15QGeoTileTextureE(
    QGeoTiledMapScene *self,
    const QGeoTileSpec *spec,
    const QSharedPointer<QGeoTileTexture> *texture) {
  self->addTile(*spec, *texture);
}

//  QSGNode *QGeoTiledMapScene::updateSceneGraph(QSGNode *oldNode,
//      QQuickWindow *window)
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZN17QGeoTiledMapScene16updateSceneGraphEP7QSGNodeP12QQuickWindow(
    QGeoTiledMapScene *self,
    QSGNode *oldNode,
    QQuickWindow *window) {
  return self->updateSceneGraph(oldNode, window);
}

//  QSet<QGeoTileSpec> QGeoTiledMapScene::texturedTiles()
extern "C" Q_DECL_EXPORT
QSet<QGeoTileSpec> *ritual_ZN17QGeoTiledMapScene13texturedTilesEv(
    QGeoTiledMapScene *self) {
  return new QSet<QGeoTileSpec>(self->texturedTiles());
}

//  void QGeoTiledMapScene::clearTexturedTiles()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapScene18clearTexturedTilesEv(
    QGeoTiledMapScene *self) {
  self->clearTexturedTiles();
}

//  void QGeoTiledMapScene::newTilesVisible(const QSet<QGeoTileSpec>
//      &newTiles)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapScene15newTilesVisibleERK4QSetI12QGeoTileSpecE(
    QGeoTiledMapScene *self,
    const QSet<QGeoTileSpec> *newTiles) {
  self->newTilesVisible(*newTiles);
}

//  void QGeoTiledMapScene::updateSceneParameters()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapScene21updateSceneParametersEv(
    QGeoTiledMapScene *self) {
  self->updateSceneParameters();
}

//  a Python function taken by a CuteQGeoTiledMapScene, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoTiledMapScene(
    QGeoTiledMapScene *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoTiledMapScene *>(self)->take(key, call);
}

//  the method list moc wrote for QGeoTiledMapScene, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGeoTiledMapScene() {
  return &QGeoTiledMapScene::staticMetaObject;
}

//  a QSet<QGeoTileSpec> a ritual of QGeoTiledMapScene gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoTiledMapScene__QSet_QGeoTileSpec(
    QSet<QGeoTileSpec> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtLocation/6.12.0/QtLocation/private/qabstractgeotilecache_p.h>

//  a QSharedPointer<QGeoTileTexture> Python holds (get)
extern "C" Q_DECL_EXPORT
QGeoTileTexture *ritual_get_QGeoTiledMapScene__qsp_QGeoTileTexture(
    QSharedPointer<QGeoTileTexture> *self) {
  return self->get();
}

//  a QSharedPointer<QGeoTileTexture> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QGeoTileTexture> *ritual_share_QGeoTiledMapScene__qsp_QGeoTileTexture(
    QGeoTileTexture *self) {
  return new QSharedPointer<QGeoTileTexture>(self);
}

//  a QSharedPointer<QGeoTileTexture> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoTiledMapScene__qsp_QGeoTileTexture(
    QSharedPointer<QGeoTileTexture> *self) {
  delete self;
}
