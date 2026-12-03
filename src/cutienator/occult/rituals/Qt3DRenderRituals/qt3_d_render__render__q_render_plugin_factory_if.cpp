//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrenderpluginfactoryif_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qrenderpluginfactoryif_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A Qt3DRender::Render::QRenderPluginFactoryIf that Python can take functions over in. Every Qt3DRender::Render::QRenderPluginFactoryIf
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQt3DRender_Render_QRenderPluginFactoryIfCall0)(const void *, const QString *, const QList<QString> *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_Render_QRenderPluginFactoryIfCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_Render_QRenderPluginFactoryIfCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_QRenderPluginFactoryIfCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_QRenderPluginFactoryIfCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_QRenderPluginFactoryIfCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_QRenderPluginFactoryIfCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_QRenderPluginFactoryIfCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_Render_QRenderPluginFactoryIf : public Qt3DRender::Render::QRenderPluginFactoryIf {
public:
  using Qt3DRender::Render::QRenderPluginFactoryIf::QRenderPluginFactoryIf;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender6Render22QRenderPluginFactoryIf6createERK7QStringRK5QListIS2_E")) {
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

  //  QRenderPlugin
  //      *Qt3DRender::Render::QRenderPluginFactoryIf::create(const QString
  //      &key, const QStringList &paramList)
  Qt3DRender::Render::QRenderPlugin *create(
      const QString &key,
      const QStringList &paramList) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DRender_Render_QRenderPluginFactoryIfCall0 cuteCall = reinterpret_cast<CuteQt3DRender_Render_QRenderPluginFactoryIfCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &key, &paramList, &cuteHandled);
      if (cuteHandled) return static_cast<Qt3DRender::Render::QRenderPlugin *>(cuteGiven);
    }
    return Qt3DRender::Render::QRenderPluginFactoryIf::create(key, paramList);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DRender_Render_QRenderPluginFactoryIfCall1 cuteCall = reinterpret_cast<CuteQt3DRender_Render_QRenderPluginFactoryIfCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DRender_Render_QRenderPluginFactoryIfCall2 cuteCall = reinterpret_cast<CuteQt3DRender_Render_QRenderPluginFactoryIfCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DRender_Render_QRenderPluginFactoryIfCall3 cuteCall = reinterpret_cast<CuteQt3DRender_Render_QRenderPluginFactoryIfCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DRender_Render_QRenderPluginFactoryIfCall4 cuteCall = reinterpret_cast<CuteQt3DRender_Render_QRenderPluginFactoryIfCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQt3DRender_Render_QRenderPluginFactoryIfCall5 cuteCall = reinterpret_cast<CuteQt3DRender_Render_QRenderPluginFactoryIfCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQt3DRender_Render_QRenderPluginFactoryIfCall6 cuteCall = reinterpret_cast<CuteQt3DRender_Render_QRenderPluginFactoryIfCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQt3DRender_Render_QRenderPluginFactoryIfCall7 cuteCall = reinterpret_cast<CuteQt3DRender_Render_QRenderPluginFactoryIfCall7>(taken[7]);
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::Render::QRenderPluginFactoryIf::metaObject();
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
    return Qt3DRender::Render::QRenderPluginFactoryIf::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject
//      *Qt3DRender::Render::QRenderPluginFactoryIf::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender6Render22QRenderPluginFactoryIf10metaObjectEv(
    const Qt3DRender::Render::QRenderPluginFactoryIf *self) {
  return self->metaObject();
}

//  void *Qt3DRender::Render::QRenderPluginFactoryIf::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender6Render22QRenderPluginFactoryIf11qt_metacastEPKc(
    Qt3DRender::Render::QRenderPluginFactoryIf *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int
//      Qt3DRender::Render::QRenderPluginFactoryIf::qt_metacall(QMetaObject::
//      Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender6Render22QRenderPluginFactoryIf11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::Render::QRenderPluginFactoryIf *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::Render::QRenderPluginFactoryIf::tr(const char *s,
//      const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender6Render22QRenderPluginFactoryIf2trEPKcS3_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(
      Qt3DRender::Render::QRenderPluginFactoryIf::tr(
          s,
          c,
          n));
}

//  Qt3DRender::Render::QRenderPluginFactoryIf::QRenderPluginFactoryIf(QObjec
//      t *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::QRenderPluginFactoryIf *ritual_ZN10Qt3DRender6Render22QRenderPluginFactoryIfC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DRender_Render_QRenderPluginFactoryIf(parent);
}

//  Qt3DRender::Render::QRenderPluginFactoryIf::~QRenderPluginFactoryIf()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render22QRenderPluginFactoryIfD1Ev(
    Qt3DRender::Render::QRenderPluginFactoryIf *self) {
  delete self;
}

//  QRenderPlugin *Qt3DRender::Render::QRenderPluginFactoryIf::create(const
//      QString &key, const QStringList &paramList)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::QRenderPlugin *ritual_ZN10Qt3DRender6Render22QRenderPluginFactoryIf6createERK7QStringRK5QListIS2_E(
    Qt3DRender::Render::QRenderPluginFactoryIf *self,
    const QString *key,
    const QList<QString> *paramList) {
  return self->create(*key, *paramList);
}

//  a Python function taken by a
//      CuteQt3DRender_Render_QRenderPluginFactoryIf, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_QRenderPluginFactoryIf(
    Qt3DRender::Render::QRenderPluginFactoryIf *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_QRenderPluginFactoryIf *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::Render::QRenderPluginFactoryIf,
//      for the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_Render_QRenderPluginFactoryIf() {
  return &Qt3DRender::Render::QRenderPluginFactoryIf::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QRenderPlugin *Qt3DRender::Render::QRenderPluginFactoryIf::create(const
//      QString &key, const QStringList &paramList)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::QRenderPlugin *ritual_own_ZN10Qt3DRender6Render22QRenderPluginFactoryIf6createERK7QStringRK5QListIS2_E(
    Qt3DRender::Render::QRenderPluginFactoryIf *self,
    const QString *key,
    const QList<QString> *paramList) {
  return self->Qt3DRender::Render::QRenderPluginFactoryIf::create(
      *key,
      *paramList);
}
