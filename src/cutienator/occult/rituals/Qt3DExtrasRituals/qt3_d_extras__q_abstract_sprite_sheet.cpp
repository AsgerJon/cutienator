//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/qabstractspritesheet.h, Qt 6.12.0. Changes made here are lost,
//  save 'setTexture', written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <Qt3DExtras/qabstractspritesheet.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtGui/QMatrix3x3>

//  A Qt3DExtras::QAbstractSpriteSheet that Python can take functions over in. Every Qt3DExtras::QAbstractSpriteSheet
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DExtras_QAbstractSpriteSheetCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DExtras_QAbstractSpriteSheetCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QAbstractSpriteSheetCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QAbstractSpriteSheetCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QAbstractSpriteSheetCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QAbstractSpriteSheetCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QAbstractSpriteSheetCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DExtras_QAbstractSpriteSheet : public Qt3DExtras::QAbstractSpriteSheet {
public:
  using Qt3DExtras::QAbstractSpriteSheet::QAbstractSpriteSheet;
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
      CuteQt3DExtras_QAbstractSpriteSheetCall0 cuteCall = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetCall0>(taken[0]);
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
      CuteQt3DExtras_QAbstractSpriteSheetCall1 cuteCall = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetCall1>(taken[1]);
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
      CuteQt3DExtras_QAbstractSpriteSheetCall2 cuteCall = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetCall2>(taken[2]);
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
      CuteQt3DExtras_QAbstractSpriteSheetCall3 cuteCall = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetCall3>(taken[3]);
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
      CuteQt3DExtras_QAbstractSpriteSheetCall4 cuteCall = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetCall4>(taken[4]);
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
      CuteQt3DExtras_QAbstractSpriteSheetCall5 cuteCall = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetCall5>(taken[5]);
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
      CuteQt3DExtras_QAbstractSpriteSheetCall6 cuteCall = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DExtras::QAbstractSpriteSheet::metaObject();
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
    return Qt3DExtras::QAbstractSpriteSheet::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DExtras::QAbstractSpriteSheet::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DExtras20QAbstractSpriteSheet10metaObjectEv(
    const Qt3DExtras::QAbstractSpriteSheet *self) {
  return self->metaObject();
}

//  void *Qt3DExtras::QAbstractSpriteSheet::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DExtras20QAbstractSpriteSheet11qt_metacastEPKc(
    Qt3DExtras::QAbstractSpriteSheet *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DExtras::QAbstractSpriteSheet::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DExtras20QAbstractSpriteSheet11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DExtras::QAbstractSpriteSheet *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DExtras::QAbstractSpriteSheet::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DExtras20QAbstractSpriteSheet2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DExtras::QAbstractSpriteSheet::tr(s, c, n));
}

//  Qt3DExtras::QAbstractSpriteSheet::~QAbstractSpriteSheet()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QAbstractSpriteSheetD1Ev(
    Qt3DExtras::QAbstractSpriteSheet *self) {
  delete self;
}

//  Qt3DRender::QAbstractTexture *Qt3DExtras::QAbstractSpriteSheet::texture()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture *ritual_ZNK10Qt3DExtras20QAbstractSpriteSheet7textureEv(
    const Qt3DExtras::QAbstractSpriteSheet *self) {
  return self->texture();
}

//  QMatrix3x3 Qt3DExtras::QAbstractSpriteSheet::textureTransform() const
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_ZNK10Qt3DExtras20QAbstractSpriteSheet16textureTransformEv(
    const Qt3DExtras::QAbstractSpriteSheet *self) {
  return new QMatrix3x3(self->textureTransform());
}

//  int Qt3DExtras::QAbstractSpriteSheet::currentIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DExtras20QAbstractSpriteSheet12currentIndexEv(
    const Qt3DExtras::QAbstractSpriteSheet *self) {
  return self->currentIndex();
}

//  void
//      Qt3DExtras::QAbstractSpriteSheet::setTexture(Qt3DRender::QAbstractTex
//      ture *texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QAbstractSpriteSheet10setTextureEPN10Qt3DRender16QAbstractTextureE(
    Qt3DExtras::QAbstractSpriteSheet *self,
    Qt3DRender::QAbstractTexture *texture) {
  self->setTexture(texture);
  //  By hand on 2026-12-24 (the ledger's P272): Qt keeps its bare address.
  if (texture)
    QObject::connect(texture, &QObject::destroyed, self, [self, texture] {
      if (self->texture() == texture)
        self->setTexture(nullptr);
    });
}

//  void Qt3DExtras::QAbstractSpriteSheet::setCurrentIndex(int currentIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QAbstractSpriteSheet15setCurrentIndexEi(
    Qt3DExtras::QAbstractSpriteSheet *self,
    int currentIndex) {
  self->setCurrentIndex(currentIndex);
}

//  void Qt3DExtras::QAbstractSpriteSheet::textureChanged(Qt3DRender::QAbstra
//      ctTexture *texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QAbstractSpriteSheet14textureChangedEPN10Qt3DRender16QAbstractTextureE(
    Qt3DExtras::QAbstractSpriteSheet *self,
    Qt3DRender::QAbstractTexture *texture) {
  self->textureChanged(texture);
}

//  void Qt3DExtras::QAbstractSpriteSheet::textureTransformChanged(const
//      QMatrix3x3 &textureTransform)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QAbstractSpriteSheet23textureTransformChangedERK14QGenericMatrixILi3ELi3EfE(
    Qt3DExtras::QAbstractSpriteSheet *self,
    const QMatrix3x3 *textureTransform) {
  self->textureTransformChanged(*textureTransform);
}

//  void Qt3DExtras::QAbstractSpriteSheet::currentIndexChanged(int
//      currentIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QAbstractSpriteSheet19currentIndexChangedEi(
    Qt3DExtras::QAbstractSpriteSheet *self,
    int currentIndex) {
  self->currentIndexChanged(currentIndex);
}

//  a Python function taken by a CuteQt3DExtras_QAbstractSpriteSheet, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QAbstractSpriteSheet(
    Qt3DExtras::QAbstractSpriteSheet *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QAbstractSpriteSheet *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DExtras::QAbstractSpriteSheet, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DExtras_QAbstractSpriteSheet() {
  return &Qt3DExtras::QAbstractSpriteSheet::staticMetaObject;
}

//  a QMatrix3x3 a ritual of Qt3DExtras::QAbstractSpriteSheet gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DExtras_QAbstractSpriteSheet__QMatrix3x3(
    QMatrix3x3 *self) {
  delete self;
}
