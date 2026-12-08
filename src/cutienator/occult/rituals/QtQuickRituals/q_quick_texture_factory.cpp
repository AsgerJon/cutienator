//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qquickimageprovider.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qquickimageprovider.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtGui/qimage.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuickTextureFactory that Python can take functions over in. Every QQuickTextureFactory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQQuickTextureFactoryCall0)(const void *, QQuickWindow *, int *);
typedef const QSize * (*CuteQQuickTextureFactoryCall1)(const void *, int *);
typedef int (*CuteQQuickTextureFactoryCall2)(const void *, int *);
typedef const QImage * (*CuteQQuickTextureFactoryCall3)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickTextureFactoryCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickTextureFactoryCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTextureFactoryCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTextureFactoryCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTextureFactoryCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTextureFactoryCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTextureFactoryCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickTextureFactory : public QQuickTextureFactory {
public:
  using QQuickTextureFactory::QQuickTextureFactory;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK20QQuickTextureFactory13createTextureEP12QQuickWindow")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QQuickTextureFactory11textureSizeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QQuickTextureFactory16textureByteCountEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QQuickTextureFactory5imageEv")) {
      taken[3] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QSGTexture *QQuickTextureFactory::createTexture(QQuickWindow *window)
  //      const
  QSGTexture *createTexture(QQuickWindow *window) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickTextureFactoryCall0 cuteCall = reinterpret_cast<CuteQQuickTextureFactoryCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, window, &cuteHandled);
      if (cuteHandled) return static_cast<QSGTexture *>(cuteGiven);
    }
    return nullptr;
  }

  //  QSize QQuickTextureFactory::textureSize() const
  QSize textureSize() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickTextureFactoryCall1 cuteCall = reinterpret_cast<CuteQQuickTextureFactoryCall1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSize();
  }

  //  int QQuickTextureFactory::textureByteCount() const
  int textureByteCount() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickTextureFactoryCall2 cuteCall = reinterpret_cast<CuteQQuickTextureFactoryCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  QImage QQuickTextureFactory::image() const
  QImage image() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickTextureFactoryCall3 cuteCall = reinterpret_cast<CuteQQuickTextureFactoryCall3>(taken[3]);
      const QImage * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickTextureFactory::image();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickTextureFactoryCall4 cuteCall = reinterpret_cast<CuteQQuickTextureFactoryCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickTextureFactoryCall5 cuteCall = reinterpret_cast<CuteQQuickTextureFactoryCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickTextureFactoryCall6 cuteCall = reinterpret_cast<CuteQQuickTextureFactoryCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickTextureFactoryCall7 cuteCall = reinterpret_cast<CuteQQuickTextureFactoryCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickTextureFactoryCall8 cuteCall = reinterpret_cast<CuteQQuickTextureFactoryCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickTextureFactoryCall9 cuteCall = reinterpret_cast<CuteQQuickTextureFactoryCall9>(taken[9]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickTextureFactoryCall10 cuteCall = reinterpret_cast<CuteQQuickTextureFactoryCall10>(taken[10]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickTextureFactory::metaObject();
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
    return QQuickTextureFactory::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickTextureFactory::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QQuickTextureFactory10metaObjectEv(
    const QQuickTextureFactory *self) {
  return self->metaObject();
}

//  void *QQuickTextureFactory::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QQuickTextureFactory11qt_metacastEPKc(
    QQuickTextureFactory *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickTextureFactory::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQuickTextureFactory11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickTextureFactory *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickTextureFactory::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QQuickTextureFactory2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickTextureFactory::tr(s, c, n));
}

//  QQuickTextureFactory::QQuickTextureFactory()
extern "C" Q_DECL_EXPORT
QQuickTextureFactory *ritual_ZN20QQuickTextureFactoryC1Ev() {
  return new CuteQQuickTextureFactory();
}

//  QQuickTextureFactory::~QQuickTextureFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextureFactoryD1Ev(QQuickTextureFactory *self) {
  delete self;
}

//  QSGTexture *QQuickTextureFactory::createTexture(QQuickWindow *window)
//      const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZNK20QQuickTextureFactory13createTextureEP12QQuickWindow(
    const QQuickTextureFactory *self,
    QQuickWindow *window) {
  return self->createTexture(window);
}

//  QSize QQuickTextureFactory::textureSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK20QQuickTextureFactory11textureSizeEv(
    const QQuickTextureFactory *self) {
  return new QSize(self->textureSize());
}

//  int QQuickTextureFactory::textureByteCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QQuickTextureFactory16textureByteCountEv(
    const QQuickTextureFactory *self) {
  return self->textureByteCount();
}

//  QImage QQuickTextureFactory::image() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK20QQuickTextureFactory5imageEv(
    const QQuickTextureFactory *self) {
  return new QImage(self->image());
}

//  QQuickTextureFactory *QQuickTextureFactory::textureFactoryForImage(const
//      QImage &image)
extern "C" Q_DECL_EXPORT
QQuickTextureFactory *ritual_ZN20QQuickTextureFactory22textureFactoryForImageERK6QImage(
    const QImage *image) {
  return QQuickTextureFactory::textureFactoryForImage(*image);
}

//  a Python function taken by a CuteQQuickTextureFactory, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickTextureFactory(
    QQuickTextureFactory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickTextureFactory *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickTextureFactory, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickTextureFactory() {
  return &QQuickTextureFactory::staticMetaObject;
}

//  QImage QQuickTextureFactory::image() const
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZNK20QQuickTextureFactory5imageEv(
    const QQuickTextureFactory *self) {
  return new QImage(self->QQuickTextureFactory::image());
}
