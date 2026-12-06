//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qpaintedtextureimage.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DRender/qpaintedtextureimage.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <Qt3DRender/Qt3DRender>

//  A Qt3DRender::QPaintedTextureImage that Python can take functions over in. Every Qt3DRender::QPaintedTextureImage
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QPaintedTextureImageCall0)(const void *, QPainter *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QPaintedTextureImageCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QPaintedTextureImageCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPaintedTextureImageCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPaintedTextureImageCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPaintedTextureImageCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPaintedTextureImageCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QPaintedTextureImageCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QPaintedTextureImage : public Qt3DRender::QPaintedTextureImage {
public:
  using Qt3DRender::QPaintedTextureImage::QPaintedTextureImage;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender20QPaintedTextureImage5paintEP8QPainter")) {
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

  //  void Qt3DRender::QPaintedTextureImage::paint(QPainter *painter)
  void paint(QPainter *painter) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QPaintedTextureImageCall0 call = reinterpret_cast<CuteQt3DRender_QPaintedTextureImageCall0>(taken[0]);
      call(this, painter, &handled);
      if (handled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QPaintedTextureImageCall1 call = reinterpret_cast<CuteQt3DRender_QPaintedTextureImageCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QPaintedTextureImageCall2 call = reinterpret_cast<CuteQt3DRender_QPaintedTextureImageCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DRender_QPaintedTextureImageCall3 call = reinterpret_cast<CuteQt3DRender_QPaintedTextureImageCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQt3DRender_QPaintedTextureImageCall4 call = reinterpret_cast<CuteQt3DRender_QPaintedTextureImageCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQt3DRender_QPaintedTextureImageCall5 call = reinterpret_cast<CuteQt3DRender_QPaintedTextureImageCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQt3DRender_QPaintedTextureImageCall6 call = reinterpret_cast<CuteQt3DRender_QPaintedTextureImageCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQt3DRender_QPaintedTextureImageCall7 call = reinterpret_cast<CuteQt3DRender_QPaintedTextureImageCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QPaintedTextureImage::metaObject();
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
    return Qt3DRender::QPaintedTextureImage::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QPaintedTextureImage::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender20QPaintedTextureImage10metaObjectEv(
    const Qt3DRender::QPaintedTextureImage *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QPaintedTextureImage::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender20QPaintedTextureImage11qt_metacastEPKc(
    Qt3DRender::QPaintedTextureImage *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QPaintedTextureImage::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender20QPaintedTextureImage11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QPaintedTextureImage *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QPaintedTextureImage::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender20QPaintedTextureImage2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QPaintedTextureImage::tr(s, c, n));
}

//  Qt3DRender::QPaintedTextureImage::QPaintedTextureImage(Qt3DCore::QNode
//      *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QPaintedTextureImage *ritual_ZN10Qt3DRender20QPaintedTextureImageC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QPaintedTextureImage(parent);
}

//  Qt3DRender::QPaintedTextureImage::~QPaintedTextureImage()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QPaintedTextureImageD1Ev(
    Qt3DRender::QPaintedTextureImage *self) {
  delete self;
}

//  int Qt3DRender::QPaintedTextureImage::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender20QPaintedTextureImage5widthEv(
    const Qt3DRender::QPaintedTextureImage *self) {
  return self->width();
}

//  int Qt3DRender::QPaintedTextureImage::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender20QPaintedTextureImage6heightEv(
    const Qt3DRender::QPaintedTextureImage *self) {
  return self->height();
}

//  QSize Qt3DRender::QPaintedTextureImage::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK10Qt3DRender20QPaintedTextureImage4sizeEv(
    const Qt3DRender::QPaintedTextureImage *self) {
  return new QSize(self->size());
}

//  void Qt3DRender::QPaintedTextureImage::update(const QRect &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QPaintedTextureImage6updateERK5QRect(
    Qt3DRender::QPaintedTextureImage *self,
    const QRect *rect) {
  self->update(*rect);
}

//  void Qt3DRender::QPaintedTextureImage::setWidth(int w)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QPaintedTextureImage8setWidthEi(
    Qt3DRender::QPaintedTextureImage *self,
    int w) {
  self->setWidth(w);
}

//  void Qt3DRender::QPaintedTextureImage::setHeight(int h)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QPaintedTextureImage9setHeightEi(
    Qt3DRender::QPaintedTextureImage *self,
    int h) {
  self->setHeight(h);
}

//  void Qt3DRender::QPaintedTextureImage::setSize(QSize size)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QPaintedTextureImage7setSizeE5QSize(
    Qt3DRender::QPaintedTextureImage *self,
    const QSize *size) {
  self->setSize(*size);
}

//  void Qt3DRender::QPaintedTextureImage::widthChanged(int w)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QPaintedTextureImage12widthChangedEi(
    Qt3DRender::QPaintedTextureImage *self,
    int w) {
  self->widthChanged(w);
}

//  void Qt3DRender::QPaintedTextureImage::heightChanged(int w)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QPaintedTextureImage13heightChangedEi(
    Qt3DRender::QPaintedTextureImage *self,
    int w) {
  self->heightChanged(w);
}

//  void Qt3DRender::QPaintedTextureImage::sizeChanged(QSize size)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QPaintedTextureImage11sizeChangedE5QSize(
    Qt3DRender::QPaintedTextureImage *self,
    const QSize *size) {
  self->sizeChanged(*size);
}

//  void Qt3DRender::QPaintedTextureImage::paint(QPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QPaintedTextureImage5paintEP8QPainter(
    Qt3DRender::QPaintedTextureImage *self,
    QPainter *painter) {
  self->paint(painter);
}

//  QPaintedTextureImagePrivate *Qt3DRender::QPaintedTextureImage::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QPaintedTextureImagePrivate *ritual_ZN10Qt3DRender20QPaintedTextureImage6d_funcEv(
    Qt3DRender::QPaintedTextureImage *self) {
  return self->d_func();
}

//  const QPaintedTextureImagePrivate
//      *Qt3DRender::QPaintedTextureImage::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QPaintedTextureImagePrivate *ritual_ZNK10Qt3DRender20QPaintedTextureImage6d_funcEv(
    const Qt3DRender::QPaintedTextureImage *self) {
  return self->d_func();
}

//  QTextureImageDataGeneratorPtr
//      Qt3DRender::QPaintedTextureImage::dataGenerator() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageDataGeneratorPtr *ritual_ZNK10Qt3DRender20QPaintedTextureImage13dataGeneratorEv(
    const Qt3DRender::QPaintedTextureImage *self) {
  return new Qt3DRender::QTextureImageDataGeneratorPtr(
      self->dataGenerator());
}

//  a Python function taken by a CuteQt3DRender_QPaintedTextureImage, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QPaintedTextureImage(
    Qt3DRender::QPaintedTextureImage *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QPaintedTextureImage *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QPaintedTextureImage, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QPaintedTextureImage() {
  return &Qt3DRender::QPaintedTextureImage::staticMetaObject;
}

//  a Qt3DRender::QTextureImageDataGeneratorPtr a ritual of
//      Qt3DRender::QPaintedTextureImage gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QPaintedTextureImage__Qt3DRender_QTextureImageDataGeneratorPtr(
    Qt3DRender::QTextureImageDataGeneratorPtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/qtextureimagedatagenerator.h>

//  a QSharedPointer<Qt3DRender::QTextureImageDataGenerator> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageDataGenerator *ritual_get_Qt3DRender_QPaintedTextureImage__qsp_Qt3DRender_QTextureImageDataGenerator(
    QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::QTextureImageDataGenerator> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *ritual_share_Qt3DRender_QPaintedTextureImage__qsp_Qt3DRender_QTextureImageDataGenerator(
    Qt3DRender::QTextureImageDataGenerator *self) {
  return new QSharedPointer<Qt3DRender::QTextureImageDataGenerator>(self);
}

//  a QSharedPointer<Qt3DRender::QTextureImageDataGenerator> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QPaintedTextureImage__qsp_Qt3DRender_QTextureImageDataGenerator(
    QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *self) {
  delete self;
}
