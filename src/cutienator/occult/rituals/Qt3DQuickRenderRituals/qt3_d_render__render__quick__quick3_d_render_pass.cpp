//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/quick3drenderpass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/quick3drenderpass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <Qt3DRender/Qt3DRender>

//  A Qt3DRender::Render::Quick::Quick3DRenderPass that Python can take functions over in. Every Qt3DRender::Render::Quick::Quick3DRenderPass
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_Render_Quick_Quick3DRenderPassCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_Render_Quick_Quick3DRenderPassCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_Quick_Quick3DRenderPassCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_Quick_Quick3DRenderPassCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_Quick_Quick3DRenderPassCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_Quick_Quick3DRenderPassCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_Quick_Quick3DRenderPassCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_Render_Quick_Quick3DRenderPass : public Qt3DRender::Render::Quick::Quick3DRenderPass {
public:
  using Qt3DRender::Render::Quick::Quick3DRenderPass::Quick3DRenderPass;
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
      CuteQt3DRender_Render_Quick_Quick3DRenderPassCall0 call = reinterpret_cast<CuteQt3DRender_Render_Quick_Quick3DRenderPassCall0>(taken[0]);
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
      CuteQt3DRender_Render_Quick_Quick3DRenderPassCall1 call = reinterpret_cast<CuteQt3DRender_Render_Quick_Quick3DRenderPassCall1>(taken[1]);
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
      CuteQt3DRender_Render_Quick_Quick3DRenderPassCall2 call = reinterpret_cast<CuteQt3DRender_Render_Quick_Quick3DRenderPassCall2>(taken[2]);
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
      CuteQt3DRender_Render_Quick_Quick3DRenderPassCall3 call = reinterpret_cast<CuteQt3DRender_Render_Quick_Quick3DRenderPassCall3>(taken[3]);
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
      CuteQt3DRender_Render_Quick_Quick3DRenderPassCall4 call = reinterpret_cast<CuteQt3DRender_Render_Quick_Quick3DRenderPassCall4>(taken[4]);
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
      CuteQt3DRender_Render_Quick_Quick3DRenderPassCall5 call = reinterpret_cast<CuteQt3DRender_Render_Quick_Quick3DRenderPassCall5>(taken[5]);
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
      CuteQt3DRender_Render_Quick_Quick3DRenderPassCall6 call = reinterpret_cast<CuteQt3DRender_Render_Quick_Quick3DRenderPassCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::Render::Quick::Quick3DRenderPass::metaObject();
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
    return Qt3DRender::Render::Quick::Quick3DRenderPass::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject
//      *Qt3DRender::Render::Quick::Quick3DRenderPass::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender6Render5Quick17Quick3DRenderPass10metaObjectEv(
    const Qt3DRender::Render::Quick::Quick3DRenderPass *self) {
  return self->metaObject();
}

//  void *Qt3DRender::Render::Quick::Quick3DRenderPass::qt_metacast(const
//      char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender6Render5Quick17Quick3DRenderPass11qt_metacastEPKc(
    Qt3DRender::Render::Quick::Quick3DRenderPass *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::Render::Quick::Quick3DRenderPass::qt_metacall(QMetaObject
//      ::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender6Render5Quick17Quick3DRenderPass11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::Render::Quick::Quick3DRenderPass *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::Render::Quick::Quick3DRenderPass::tr(const char *s,
//      const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender6Render5Quick17Quick3DRenderPass2trEPKcS4_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(
      Qt3DRender::Render::Quick::Quick3DRenderPass::tr(
          s,
          c,
          n));
}

//  Qt3DRender::Render::Quick::Quick3DRenderPass::Quick3DRenderPass(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Quick::Quick3DRenderPass *ritual_ZN10Qt3DRender6Render5Quick17Quick3DRenderPassC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DRender_Render_Quick_Quick3DRenderPass(parent);
}

//  QQmlListProperty<QFilterKey>
//      Qt3DRender::Render::Quick::Quick3DRenderPass::filterKeyList()
extern "C" Q_DECL_EXPORT
QQmlListProperty<Qt3DRender::QFilterKey> *ritual_ZN10Qt3DRender6Render5Quick17Quick3DRenderPass13filterKeyListEv(
    Qt3DRender::Render::Quick::Quick3DRenderPass *self) {
  return new QQmlListProperty<Qt3DRender::QFilterKey>(self->filterKeyList());
}

//  QQmlListProperty<QRenderState>
//      Qt3DRender::Render::Quick::Quick3DRenderPass::renderStateList()
extern "C" Q_DECL_EXPORT
QQmlListProperty<Qt3DRender::QRenderState> *ritual_ZN10Qt3DRender6Render5Quick17Quick3DRenderPass15renderStateListEv(
    Qt3DRender::Render::Quick::Quick3DRenderPass *self) {
  return new QQmlListProperty<Qt3DRender::QRenderState>(
      self->renderStateList());
}

//  QQmlListProperty<QParameter>
//      Qt3DRender::Render::Quick::Quick3DRenderPass::parameterList()
extern "C" Q_DECL_EXPORT
QQmlListProperty<Qt3DRender::QParameter> *ritual_ZN10Qt3DRender6Render5Quick17Quick3DRenderPass13parameterListEv(
    Qt3DRender::Render::Quick::Quick3DRenderPass *self) {
  return new QQmlListProperty<Qt3DRender::QParameter>(self->parameterList());
}

//  QRenderPass
//      *Qt3DRender::Render::Quick::Quick3DRenderPass::parentRenderPass()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_ZNK10Qt3DRender6Render5Quick17Quick3DRenderPass16parentRenderPassEv(
    const Qt3DRender::Render::Quick::Quick3DRenderPass *self) {
  return self->parentRenderPass();
}

//  a Python function taken by a
//      CuteQt3DRender_Render_Quick_Quick3DRenderPass, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_Quick_Quick3DRenderPass(
    Qt3DRender::Render::Quick::Quick3DRenderPass *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_Quick_Quick3DRenderPass *>(self)->take(key, call);
}

//  the method list moc wrote for
//      Qt3DRender::Render::Quick::Quick3DRenderPass, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_Render_Quick_Quick3DRenderPass() {
  return &Qt3DRender::Render::Quick::Quick3DRenderPass::staticMetaObject;
}

//  a QQmlListProperty<Qt3DRender::QFilterKey> a ritual of
//      Qt3DRender::Render::Quick::Quick3DRenderPass gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_Quick_Quick3DRenderPass__QQmlListProperty_Qt3DRender_QFilterKey(
    QQmlListProperty<Qt3DRender::QFilterKey> *self) {
  delete self;
}

//  a QQmlListProperty<Qt3DRender::QRenderState> a ritual of
//      Qt3DRender::Render::Quick::Quick3DRenderPass gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_Quick_Quick3DRenderPass__QQmlListProperty_Qt3DRender_QRenderState(
    QQmlListProperty<Qt3DRender::QRenderState> *self) {
  delete self;
}

//  a QQmlListProperty<Qt3DRender::QParameter> a ritual of
//      Qt3DRender::Render::Quick::Quick3DRenderPass gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_Quick_Quick3DRenderPass__QQmlListProperty_Qt3DRender_QParameter(
    QQmlListProperty<Qt3DRender::QParameter> *self) {
  delete self;
}
