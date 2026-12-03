//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformbackingstore.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/qpa/qplatformbackingstore.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QPlatformTextureList that Python can take functions over in. Every QPlatformTextureList
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlatformTextureListCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlatformTextureListCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformTextureListCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformTextureListCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformTextureListCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformTextureListCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformTextureListCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPlatformTextureList : public QPlatformTextureList {
public:
  using QPlatformTextureList::QPlatformTextureList;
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
      CuteQPlatformTextureListCall0 call = reinterpret_cast<CuteQPlatformTextureListCall0>(taken[0]);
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
      CuteQPlatformTextureListCall1 call = reinterpret_cast<CuteQPlatformTextureListCall1>(taken[1]);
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
      CuteQPlatformTextureListCall2 call = reinterpret_cast<CuteQPlatformTextureListCall2>(taken[2]);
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
      CuteQPlatformTextureListCall3 call = reinterpret_cast<CuteQPlatformTextureListCall3>(taken[3]);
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
      CuteQPlatformTextureListCall4 call = reinterpret_cast<CuteQPlatformTextureListCall4>(taken[4]);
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
      CuteQPlatformTextureListCall5 call = reinterpret_cast<CuteQPlatformTextureListCall5>(taken[5]);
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
      CuteQPlatformTextureListCall6 call = reinterpret_cast<CuteQPlatformTextureListCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QPlatformTextureList::metaObject();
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
    return QPlatformTextureList::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPlatformTextureList::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QPlatformTextureList10metaObjectEv(
    const QPlatformTextureList *self) {
  return self->metaObject();
}

//  void *QPlatformTextureList::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QPlatformTextureList11qt_metacastEPKc(
    QPlatformTextureList *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPlatformTextureList::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QPlatformTextureList11qt_metacallEN11QMetaObject4CallEiPPv(
    QPlatformTextureList *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPlatformTextureList::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QPlatformTextureList2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlatformTextureList::tr(s, c, n));
}

//  QPlatformTextureListPrivate *QPlatformTextureList::d_func()
extern "C" Q_DECL_EXPORT
QPlatformTextureListPrivate *ritual_ZN20QPlatformTextureList6d_funcEv(
    QPlatformTextureList *self) {
  return self->d_func();
}

//  const QPlatformTextureListPrivate *QPlatformTextureList::d_func() const
extern "C" Q_DECL_EXPORT
const QPlatformTextureListPrivate *ritual_ZNK20QPlatformTextureList6d_funcEv(
    const QPlatformTextureList *self) {
  return self->d_func();
}

//  QPlatformTextureList::QPlatformTextureList(QObject *parent)
extern "C" Q_DECL_EXPORT
QPlatformTextureList *ritual_ZN20QPlatformTextureListC1EP7QObject(
    QObject *parent) {
  return new CuteQPlatformTextureList(parent);
}

//  QPlatformTextureList::~QPlatformTextureList()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlatformTextureListD1Ev(QPlatformTextureList *self) {
  delete self;
}

//  int QPlatformTextureList::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QPlatformTextureList5countEv(
    const QPlatformTextureList *self) {
  return self->count();
}

//  bool QPlatformTextureList::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QPlatformTextureList7isEmptyEv(
    const QPlatformTextureList *self) {
  return self->isEmpty();
}

//  QRhiTexture *QPlatformTextureList::texture(int index) const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZNK20QPlatformTextureList7textureEi(
    const QPlatformTextureList *self,
    int index) {
  return self->texture(index);
}

//  QRhiTexture *QPlatformTextureList::textureExtra(int index) const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZNK20QPlatformTextureList12textureExtraEi(
    const QPlatformTextureList *self,
    int index) {
  return self->textureExtra(index);
}

//  QRect QPlatformTextureList::geometry(int index) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK20QPlatformTextureList8geometryEi(
    const QPlatformTextureList *self,
    int index) {
  return new QRect(self->geometry(index));
}

//  QRect QPlatformTextureList::clipRect(int index) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK20QPlatformTextureList8clipRectEi(
    const QPlatformTextureList *self,
    int index) {
  return new QRect(self->clipRect(index));
}

//  void *QPlatformTextureList::source(int index)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QPlatformTextureList6sourceEi(
    QPlatformTextureList *self,
    int index) {
  return self->source(index);
}

//  Flags QPlatformTextureList::flags(int index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QPlatformTextureList5flagsEi(
    const QPlatformTextureList *self,
    int index) {
  return static_cast<int>(self->flags(index).toInt());
}

//  void QPlatformTextureList::lock(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlatformTextureList4lockEb(
    QPlatformTextureList *self,
    bool on) {
  self->lock(on);
}

//  bool QPlatformTextureList::isLocked() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QPlatformTextureList8isLockedEv(
    const QPlatformTextureList *self) {
  return self->isLocked();
}

//  void QPlatformTextureList::appendTexture(void *source, QRhiTexture
//      *texture, const QRect &geometry, const QRect &clipRect, Flags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlatformTextureList13appendTextureEPvP11QRhiTextureRK5QRectS5_6QFlagsINS_4FlagEE(
    QPlatformTextureList *self,
    void *source,
    QRhiTexture *texture,
    const QRect *geometry,
    const QRect *clipRect,
    int flags) {
  self->appendTexture(
      source,
      texture,
      *geometry,
      *clipRect,
      QFlags<QPlatformTextureList::Flag>::fromInt(flags));
}

//  void QPlatformTextureList::appendTexture(void *source, QRhiTexture
//      *textureLeft, QRhiTexture *textureRight, const QRect &geometry, const
//      QRect &clipRect, Flags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlatformTextureList13appendTextureEPvP11QRhiTextureS2_RK5QRectS5_6QFlagsINS_4FlagEE(
    QPlatformTextureList *self,
    void *source,
    QRhiTexture *textureLeft,
    QRhiTexture *textureRight,
    const QRect *geometry,
    const QRect *clipRect,
    int flags) {
  self->appendTexture(
      source,
      textureLeft,
      textureRight,
      *geometry,
      *clipRect,
      QFlags<QPlatformTextureList::Flag>::fromInt(flags));
}

//  void QPlatformTextureList::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlatformTextureList5clearEv(QPlatformTextureList *self) {
  self->clear();
}

//  void QPlatformTextureList::locked(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlatformTextureList6lockedEb(
    QPlatformTextureList *self,
    bool a0) {
  self->locked(a0);
}

//  a Python function taken by a CuteQPlatformTextureList, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformTextureList(
    QPlatformTextureList *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformTextureList *>(self)->take(key, call);
}

//  the method list moc wrote for QPlatformTextureList, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlatformTextureList() {
  return &QPlatformTextureList::staticMetaObject;
}
