//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgraphicseffect.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#include <QtWidgets/qgraphicseffect.h>
#include <QtCore/qstring.h>
#include <QtGui/qbrush.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QGraphicsOpacityEffect may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQGraphicsOpacityEffect : QGraphicsOpacityEffect {
  using QGraphicsOpacityEffect::draw;
};

//  A QGraphicsOpacityEffect that Python can take functions over in. Every QGraphicsOpacityEffect
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicseffect)
typedef void (*CuteQGraphicsOpacityEffectCall0)(const void *, QPainter *, int *);
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
typedef const QRectF * (*CuteQGraphicsOpacityEffectCall1)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
typedef void (*CuteQGraphicsOpacityEffectCall2)(const void *, int, int *);
#endif  // QT_CONFIG(graphicseffect)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGraphicsOpacityEffectCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGraphicsOpacityEffectCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsOpacityEffectCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsOpacityEffectCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsOpacityEffectCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsOpacityEffectCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsOpacityEffectCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGraphicsOpacityEffect : public QGraphicsOpacityEffect {
public:
  using QGraphicsOpacityEffect::QGraphicsOpacityEffect;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicseffect)
    if (!std::strcmp(key, "_ZN15QGraphicsEffect4drawEP8QPainter")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
    if (!std::strcmp(key, "_ZNK15QGraphicsEffect15boundingRectForERK6QRectF")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
    if (!std::strcmp(key, "_ZN15QGraphicsEffect13sourceChangedE6QFlagsINS_10ChangeFlagEE")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicseffect)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(graphicseffect)
  //  void QGraphicsOpacityEffect::draw(QPainter *painter)
  void draw(QPainter *painter) override {
    if (taken[0]) {
      int handled = 0;
      CuteQGraphicsOpacityEffectCall0 call = reinterpret_cast<CuteQGraphicsOpacityEffectCall0>(taken[0]);
      call(this, painter, &handled);
      if (handled) return;
    }
    QGraphicsOpacityEffect::draw(painter);
  }
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
  //  QRectF QGraphicsEffect::boundingRectFor(const QRectF &sourceRect)
  //      const
  QRectF boundingRectFor(const QRectF &sourceRect) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQGraphicsOpacityEffectCall1 call = reinterpret_cast<CuteQGraphicsOpacityEffectCall1>(taken[1]);
      const QRectF * given = call(this, &sourceRect, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsEffect::boundingRectFor(sourceRect);
  }
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
  //  void QGraphicsEffect::sourceChanged(ChangeFlags flags)
  void sourceChanged(QGraphicsEffect::ChangeFlags flags) override {
    if (taken[2]) {
      int handled = 0;
      CuteQGraphicsOpacityEffectCall2 call = reinterpret_cast<CuteQGraphicsOpacityEffectCall2>(taken[2]);
      call(this, static_cast<int>(flags.toInt()), &handled);
      if (handled) return;
    }
    QGraphicsEffect::sourceChanged(flags);
  }
#endif  // QT_CONFIG(graphicseffect)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQGraphicsOpacityEffectCall3 call = reinterpret_cast<CuteQGraphicsOpacityEffectCall3>(taken[3]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQGraphicsOpacityEffectCall4 call = reinterpret_cast<CuteQGraphicsOpacityEffectCall4>(taken[4]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQGraphicsOpacityEffectCall5 call = reinterpret_cast<CuteQGraphicsOpacityEffectCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQGraphicsOpacityEffectCall6 call = reinterpret_cast<CuteQGraphicsOpacityEffectCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQGraphicsOpacityEffectCall7 call = reinterpret_cast<CuteQGraphicsOpacityEffectCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQGraphicsOpacityEffectCall8 call = reinterpret_cast<CuteQGraphicsOpacityEffectCall8>(taken[8]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQGraphicsOpacityEffectCall9 call = reinterpret_cast<CuteQGraphicsOpacityEffectCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : QGraphicsOpacityEffect::metaObject();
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
    return QGraphicsOpacityEffect::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGraphicsOpacityEffect::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QGraphicsOpacityEffect10metaObjectEv(
    const QGraphicsOpacityEffect *self) {
  return self->metaObject();
}

//  void *QGraphicsOpacityEffect::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QGraphicsOpacityEffect11qt_metacastEPKc(
    QGraphicsOpacityEffect *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGraphicsOpacityEffect::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QGraphicsOpacityEffect11qt_metacallEN11QMetaObject4CallEiPPv(
    QGraphicsOpacityEffect *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGraphicsOpacityEffect::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QGraphicsOpacityEffect2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGraphicsOpacityEffect::tr(s, c, n));
}

//  QGraphicsOpacityEffect::QGraphicsOpacityEffect(QObject *parent)
extern "C" Q_DECL_EXPORT
QGraphicsOpacityEffect *ritual_ZN22QGraphicsOpacityEffectC1EP7QObject(
    QObject *parent) {
  return new CuteQGraphicsOpacityEffect(parent);
}

//  QGraphicsOpacityEffect::~QGraphicsOpacityEffect()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsOpacityEffectD1Ev(QGraphicsOpacityEffect *self) {
  delete self;
}

//  qreal QGraphicsOpacityEffect::opacity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QGraphicsOpacityEffect7opacityEv(
    const QGraphicsOpacityEffect *self) {
  return self->opacity();
}

//  QBrush QGraphicsOpacityEffect::opacityMask() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK22QGraphicsOpacityEffect11opacityMaskEv(
    const QGraphicsOpacityEffect *self) {
  return new QBrush(self->opacityMask());
}

//  void QGraphicsOpacityEffect::setOpacity(qreal opacity)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsOpacityEffect10setOpacityEd(
    QGraphicsOpacityEffect *self,
    qreal opacity) {
  self->setOpacity(opacity);
}

//  void QGraphicsOpacityEffect::setOpacityMask(const QBrush &mask)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsOpacityEffect14setOpacityMaskERK6QBrush(
    QGraphicsOpacityEffect *self,
    const QBrush *mask) {
  self->setOpacityMask(*mask);
}

//  void QGraphicsOpacityEffect::opacityChanged(qreal opacity)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsOpacityEffect14opacityChangedEd(
    QGraphicsOpacityEffect *self,
    qreal opacity) {
  self->opacityChanged(opacity);
}

//  void QGraphicsOpacityEffect::opacityMaskChanged(const QBrush &mask)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsOpacityEffect18opacityMaskChangedERK6QBrush(
    QGraphicsOpacityEffect *self,
    const QBrush *mask) {
  self->opacityMaskChanged(*mask);
}

//  void QGraphicsOpacityEffect::draw(QPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsOpacityEffect4drawEP8QPainter(
    QGraphicsOpacityEffect *self,
    QPainter *painter) {
  self->draw(painter);
}

//  QGraphicsOpacityEffectPrivate *QGraphicsOpacityEffect::d_func()
extern "C" Q_DECL_EXPORT
QGraphicsOpacityEffectPrivate *ritual_ZN22QGraphicsOpacityEffect6d_funcEv(
    QGraphicsOpacityEffect *self) {
  return self->d_func();
}

//  const QGraphicsOpacityEffectPrivate *QGraphicsOpacityEffect::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QGraphicsOpacityEffectPrivate *ritual_ZNK22QGraphicsOpacityEffect6d_funcEv(
    const QGraphicsOpacityEffect *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQGraphicsOpacityEffect, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsOpacityEffect(
    QGraphicsOpacityEffect *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsOpacityEffect *>(self)->take(key, call);
}

//  the method list moc wrote for QGraphicsOpacityEffect, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGraphicsOpacityEffect() {
  return &QGraphicsOpacityEffect::staticMetaObject;
}

//  void QGraphicsOpacityEffect::draw(QPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QGraphicsOpacityEffect4drawEP8QPainter(
    QGraphicsOpacityEffect *self,
    QPainter *painter) {
  static_cast<OwnQGraphicsOpacityEffect *>(self)->OwnQGraphicsOpacityEffect::draw(
      painter);
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)
