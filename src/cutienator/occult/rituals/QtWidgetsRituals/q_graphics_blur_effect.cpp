//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgraphicseffect.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#include <QtWidgets/qgraphicseffect.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QGraphicsBlurEffect may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQGraphicsBlurEffect : QGraphicsBlurEffect {
  using QGraphicsBlurEffect::draw;
};

//  A QGraphicsBlurEffect that Python can take functions over in. Every QGraphicsBlurEffect
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicseffect)
typedef const QRectF * (*CuteQGraphicsBlurEffectCall0)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
typedef void (*CuteQGraphicsBlurEffectCall1)(const void *, QPainter *, int *);
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
typedef void (*CuteQGraphicsBlurEffectCall2)(const void *, int, int *);
#endif  // QT_CONFIG(graphicseffect)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGraphicsBlurEffectCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGraphicsBlurEffectCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsBlurEffectCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsBlurEffectCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsBlurEffectCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsBlurEffectCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsBlurEffectCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGraphicsBlurEffect : public QGraphicsBlurEffect {
public:
  using QGraphicsBlurEffect::QGraphicsBlurEffect;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicseffect)
    if (!std::strcmp(key, "_ZNK15QGraphicsEffect15boundingRectForERK6QRectF")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
    if (!std::strcmp(key, "_ZN15QGraphicsEffect4drawEP8QPainter")) {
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
  //  QRectF QGraphicsBlurEffect::boundingRectFor(const QRectF &rect) const
  QRectF boundingRectFor(const QRectF &rect) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQGraphicsBlurEffectCall0 call = reinterpret_cast<CuteQGraphicsBlurEffectCall0>(taken[0]);
      const QRectF * given = call(this, &rect, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsBlurEffect::boundingRectFor(rect);
  }
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
  //  void QGraphicsBlurEffect::draw(QPainter *painter)
  void draw(QPainter *painter) override {
    if (taken[1]) {
      int handled = 0;
      CuteQGraphicsBlurEffectCall1 call = reinterpret_cast<CuteQGraphicsBlurEffectCall1>(taken[1]);
      call(this, painter, &handled);
      if (handled) return;
    }
    QGraphicsBlurEffect::draw(painter);
  }
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
  //  void QGraphicsEffect::sourceChanged(ChangeFlags flags)
  void sourceChanged(QGraphicsEffect::ChangeFlags flags) override {
    if (taken[2]) {
      int handled = 0;
      CuteQGraphicsBlurEffectCall2 call = reinterpret_cast<CuteQGraphicsBlurEffectCall2>(taken[2]);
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
      CuteQGraphicsBlurEffectCall3 call = reinterpret_cast<CuteQGraphicsBlurEffectCall3>(taken[3]);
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
      CuteQGraphicsBlurEffectCall4 call = reinterpret_cast<CuteQGraphicsBlurEffectCall4>(taken[4]);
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
      CuteQGraphicsBlurEffectCall5 call = reinterpret_cast<CuteQGraphicsBlurEffectCall5>(taken[5]);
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
      CuteQGraphicsBlurEffectCall6 call = reinterpret_cast<CuteQGraphicsBlurEffectCall6>(taken[6]);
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
      CuteQGraphicsBlurEffectCall7 call = reinterpret_cast<CuteQGraphicsBlurEffectCall7>(taken[7]);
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
      CuteQGraphicsBlurEffectCall8 call = reinterpret_cast<CuteQGraphicsBlurEffectCall8>(taken[8]);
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
      CuteQGraphicsBlurEffectCall9 call = reinterpret_cast<CuteQGraphicsBlurEffectCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : QGraphicsBlurEffect::metaObject();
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
    return QGraphicsBlurEffect::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGraphicsBlurEffect::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QGraphicsBlurEffect10metaObjectEv(
    const QGraphicsBlurEffect *self) {
  return self->metaObject();
}

//  void *QGraphicsBlurEffect::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QGraphicsBlurEffect11qt_metacastEPKc(
    QGraphicsBlurEffect *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGraphicsBlurEffect::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QGraphicsBlurEffect11qt_metacallEN11QMetaObject4CallEiPPv(
    QGraphicsBlurEffect *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGraphicsBlurEffect::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QGraphicsBlurEffect2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGraphicsBlurEffect::tr(s, c, n));
}

//  QGraphicsBlurEffect::QGraphicsBlurEffect(QObject *parent)
extern "C" Q_DECL_EXPORT
QGraphicsBlurEffect *ritual_ZN19QGraphicsBlurEffectC1EP7QObject(
    QObject *parent) {
  return new CuteQGraphicsBlurEffect(parent);
}

//  QGraphicsBlurEffect::~QGraphicsBlurEffect()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsBlurEffectD1Ev(QGraphicsBlurEffect *self) {
  delete self;
}

//  QRectF QGraphicsBlurEffect::boundingRectFor(const QRectF &rect) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK19QGraphicsBlurEffect15boundingRectForERK6QRectF(
    const QGraphicsBlurEffect *self,
    const QRectF *rect) {
  return new QRectF(self->boundingRectFor(*rect));
}

//  qreal QGraphicsBlurEffect::blurRadius() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK19QGraphicsBlurEffect10blurRadiusEv(
    const QGraphicsBlurEffect *self) {
  return self->blurRadius();
}

//  BlurHints QGraphicsBlurEffect::blurHints() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QGraphicsBlurEffect9blurHintsEv(
    const QGraphicsBlurEffect *self) {
  return static_cast<int>(self->blurHints().toInt());
}

//  void QGraphicsBlurEffect::setBlurRadius(qreal blurRadius)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsBlurEffect13setBlurRadiusEd(
    QGraphicsBlurEffect *self,
    qreal blurRadius) {
  self->setBlurRadius(blurRadius);
}

//  void QGraphicsBlurEffect::setBlurHints(BlurHints hints)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsBlurEffect12setBlurHintsE6QFlagsINS_8BlurHintEE(
    QGraphicsBlurEffect *self,
    int hints) {
  self->setBlurHints(QFlags<QGraphicsBlurEffect::BlurHint>::fromInt(hints));
}

//  void QGraphicsBlurEffect::blurRadiusChanged(qreal blurRadius)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsBlurEffect17blurRadiusChangedEd(
    QGraphicsBlurEffect *self,
    qreal blurRadius) {
  self->blurRadiusChanged(blurRadius);
}

//  void QGraphicsBlurEffect::blurHintsChanged(BlurHints hints)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsBlurEffect16blurHintsChangedE6QFlagsINS_8BlurHintEE(
    QGraphicsBlurEffect *self,
    int hints) {
  self->blurHintsChanged(
      QFlags<QGraphicsBlurEffect::BlurHint>::fromInt(hints));
}

//  void QGraphicsBlurEffect::draw(QPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsBlurEffect4drawEP8QPainter(
    QGraphicsBlurEffect *self,
    QPainter *painter) {
  self->draw(painter);
}

//  QGraphicsBlurEffectPrivate *QGraphicsBlurEffect::d_func()
extern "C" Q_DECL_EXPORT
QGraphicsBlurEffectPrivate *ritual_ZN19QGraphicsBlurEffect6d_funcEv(
    QGraphicsBlurEffect *self) {
  return self->d_func();
}

//  const QGraphicsBlurEffectPrivate *QGraphicsBlurEffect::d_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsBlurEffectPrivate *ritual_ZNK19QGraphicsBlurEffect6d_funcEv(
    const QGraphicsBlurEffect *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQGraphicsBlurEffect, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsBlurEffect(
    QGraphicsBlurEffect *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsBlurEffect *>(self)->take(key, call);
}

//  the method list moc wrote for QGraphicsBlurEffect, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGraphicsBlurEffect() {
  return &QGraphicsBlurEffect::staticMetaObject;
}

//  QRectF QGraphicsBlurEffect::boundingRectFor(const QRectF &rect) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK19QGraphicsBlurEffect15boundingRectForERK6QRectF(
    const QGraphicsBlurEffect *self,
    const QRectF *rect) {
  return new QRectF(self->QGraphicsBlurEffect::boundingRectFor(*rect));
}

//  void QGraphicsBlurEffect::draw(QPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QGraphicsBlurEffect4drawEP8QPainter(
    QGraphicsBlurEffect *self,
    QPainter *painter) {
  static_cast<OwnQGraphicsBlurEffect *>(self)->OwnQGraphicsBlurEffect::draw(
      painter);
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)
