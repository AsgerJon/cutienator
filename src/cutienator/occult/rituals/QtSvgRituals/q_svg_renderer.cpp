//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/qsvgrenderer.h, Qt 6.12.0. Changes made here are lost, save the
//  look at some properties ('cuteChecked'), written by hand on 2026-12-23,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtSvg/qtsvgglobal.h>
#if !defined(QT_NO_SVGRENDERER)
#include <QtSvg/qsvgrenderer.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtGui/qtransform.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QSvgRenderer that Python can take functions over in. Every QSvgRenderer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSvgRendererCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSvgRendererCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSvgRendererCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSvgRendererCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSvgRendererCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSvgRendererCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSvgRendererCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSvgRenderer : public QSvgRenderer {
public:
  using QSvgRenderer::QSvgRenderer;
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
      CuteQSvgRendererCall0 cuteCall = reinterpret_cast<CuteQSvgRendererCall0>(taken[0]);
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
      CuteQSvgRendererCall1 cuteCall = reinterpret_cast<CuteQSvgRendererCall1>(taken[1]);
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
      CuteQSvgRendererCall2 cuteCall = reinterpret_cast<CuteQSvgRendererCall2>(taken[2]);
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
      CuteQSvgRendererCall3 cuteCall = reinterpret_cast<CuteQSvgRendererCall3>(taken[3]);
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
      CuteQSvgRendererCall4 cuteCall = reinterpret_cast<CuteQSvgRendererCall4>(taken[4]);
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
      CuteQSvgRendererCall5 cuteCall = reinterpret_cast<CuteQSvgRendererCall5>(taken[5]);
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
      CuteQSvgRendererCall6 cuteCall = reinterpret_cast<CuteQSvgRendererCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QSvgRenderer::metaObject();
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
    return QSvgRenderer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSvgRenderer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QSvgRenderer10metaObjectEv(
    const QSvgRenderer *self) {
  return self->metaObject();
}

//  void *QSvgRenderer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QSvgRenderer11qt_metacastEPKc(
    QSvgRenderer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSvgRenderer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QSvgRenderer11qt_metacallEN11QMetaObject4CallEiPPv(
    QSvgRenderer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSvgRenderer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QSvgRenderer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSvgRenderer::tr(s, c, n));
}

//  QSvgRenderer::QSvgRenderer(QObject *parent)
extern "C" Q_DECL_EXPORT
QSvgRenderer *ritual_ZN12QSvgRendererC1EP7QObject(QObject *parent) {
  return new CuteQSvgRenderer(parent);
}

//  QSvgRenderer::QSvgRenderer(const QString &filename, QObject *parent)
extern "C" Q_DECL_EXPORT
QSvgRenderer *ritual_ZN12QSvgRendererC1ERK7QStringP7QObject(
    const QString *filename,
    QObject *parent) {
  return new CuteQSvgRenderer(*filename, parent);
}

//  QSvgRenderer::QSvgRenderer(const QByteArray &contents, QObject *parent)
extern "C" Q_DECL_EXPORT
QSvgRenderer *ritual_ZN12QSvgRendererC1ERK10QByteArrayP7QObject(
    const QByteArray *contents,
    QObject *parent) {
  return new CuteQSvgRenderer(*contents, parent);
}

//  QSvgRenderer::QSvgRenderer(QXmlStreamReader *contents, QObject *parent)
extern "C" Q_DECL_EXPORT
QSvgRenderer *ritual_ZN12QSvgRendererC1EP16QXmlStreamReaderP7QObject(
    QXmlStreamReader *contents,
    QObject *parent) {
  return new CuteQSvgRenderer(contents, parent);
}

//  QSvgRenderer::~QSvgRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgRendererD1Ev(QSvgRenderer *self) {
  delete self;
}

//  bool QSvgRenderer::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSvgRenderer7isValidEv(const QSvgRenderer *self) {
  return self->isValid();
}

//  QSize QSvgRenderer::defaultSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK12QSvgRenderer11defaultSizeEv(const QSvgRenderer *self) {
  return new QSize(self->defaultSize());
}

//  QRect QSvgRenderer::viewBox() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK12QSvgRenderer7viewBoxEv(const QSvgRenderer *self) {
  return new QRect(self->viewBox());
}

//  QRectF QSvgRenderer::viewBoxF() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK12QSvgRenderer8viewBoxFEv(const QSvgRenderer *self) {
  return new QRectF(self->viewBoxF());
}

//  void QSvgRenderer::setViewBox(const QRect &viewbox)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgRenderer10setViewBoxERK5QRect(
    QSvgRenderer *self,
    const QRect *viewbox) {
  self->setViewBox(*viewbox);
}

//  void QSvgRenderer::setViewBox(const QRectF &viewbox)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgRenderer10setViewBoxERK6QRectF(
    QSvgRenderer *self,
    const QRectF *viewbox) {
  self->setViewBox(*viewbox);
}

//  Qt::AspectRatioMode QSvgRenderer::aspectRatioMode() const
extern "C" Q_DECL_EXPORT
Qt::AspectRatioMode ritual_ZNK12QSvgRenderer15aspectRatioModeEv(
    const QSvgRenderer *self) {
  return self->aspectRatioMode();
}

//  void QSvgRenderer::setAspectRatioMode(Qt::AspectRatioMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgRenderer18setAspectRatioModeEN2Qt15AspectRatioModeE(
    QSvgRenderer *self,
    Qt::AspectRatioMode mode) {
  self->setAspectRatioMode(mode);
}

//  QtSvg::Options QSvgRenderer::options() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QSvgRenderer7optionsEv(const QSvgRenderer *self) {
  return static_cast<int>(self->options().toInt());
}

//  void QSvgRenderer::setOptions(QtSvg::Options flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgRenderer10setOptionsE6QFlagsIN5QtSvg6OptionEE(
    QSvgRenderer *self,
    int flags) {
  self->setOptions(QFlags<QtSvg::Option>::fromInt(flags));
}

//  bool QSvgRenderer::animated() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSvgRenderer8animatedEv(const QSvgRenderer *self) {
  return self->animated();
}

//  int QSvgRenderer::framesPerSecond() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QSvgRenderer15framesPerSecondEv(const QSvgRenderer *self) {
  return self->framesPerSecond();
}

//  void QSvgRenderer::setFramesPerSecond(int num)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgRenderer18setFramesPerSecondEi(
    QSvgRenderer *self,
    int num) {
  self->setFramesPerSecond(num);
}

//  int QSvgRenderer::currentFrame() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QSvgRenderer12currentFrameEv(const QSvgRenderer *self) {
  return self->currentFrame();
}

//  void QSvgRenderer::setCurrentFrame(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgRenderer15setCurrentFrameEi(QSvgRenderer *self, int a0) {
  self->setCurrentFrame(a0);
}

//  int QSvgRenderer::animationDuration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QSvgRenderer17animationDurationEv(const QSvgRenderer *self) {
  return self->animationDuration();
}

//  bool QSvgRenderer::isAnimationEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSvgRenderer18isAnimationEnabledEv(
    const QSvgRenderer *self) {
  return self->isAnimationEnabled();
}

//  void QSvgRenderer::setAnimationEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgRenderer19setAnimationEnabledEb(
    QSvgRenderer *self,
    bool enable) {
  self->setAnimationEnabled(enable);
}

//  QRectF QSvgRenderer::boundsOnElement(const QString &id) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK12QSvgRenderer15boundsOnElementERK7QString(
    const QSvgRenderer *self,
    const QString *id) {
  return new QRectF(self->boundsOnElement(*id));
}

//  bool QSvgRenderer::elementExists(const QString &id) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSvgRenderer13elementExistsERK7QString(
    const QSvgRenderer *self,
    const QString *id) {
  return self->elementExists(*id);
}

//  QTransform QSvgRenderer::transformForElement(const QString &id) const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK12QSvgRenderer19transformForElementERK7QString(
    const QSvgRenderer *self,
    const QString *id) {
  return new QTransform(self->transformForElement(*id));
}

//  void QSvgRenderer::setDefaultOptions(QtSvg::Options flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgRenderer17setDefaultOptionsE6QFlagsIN5QtSvg6OptionEE(
    int flags) {
  QSvgRenderer::setDefaultOptions(QFlags<QtSvg::Option>::fromInt(flags));
}

//  bool QSvgRenderer::load(const QString &filename)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QSvgRenderer4loadERK7QString(
    QSvgRenderer *self,
    const QString *filename) {
  return self->load(*filename);
}

//  bool QSvgRenderer::load(const QByteArray &contents)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QSvgRenderer4loadERK10QByteArray(
    QSvgRenderer *self,
    const QByteArray *contents) {
  return self->load(*contents);
}

//  bool QSvgRenderer::load(QXmlStreamReader *contents)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QSvgRenderer4loadEP16QXmlStreamReader(
    QSvgRenderer *self,
    QXmlStreamReader *contents) {
  return self->load(contents);
}

//  void QSvgRenderer::render(QPainter *p)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgRenderer6renderEP8QPainter(
    QSvgRenderer *self,
    QPainter *p) {
  self->render(p);
}

//  void QSvgRenderer::render(QPainter *p, const QRectF &bounds)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgRenderer6renderEP8QPainterRK6QRectF(
    QSvgRenderer *self,
    QPainter *p,
    const QRectF *bounds) {
  self->render(p, *bounds);
}

//  void QSvgRenderer::render(QPainter *p, const QString &elementId, const
//      QRectF &bounds)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgRenderer6renderEP8QPainterRK7QStringRK6QRectF(
    QSvgRenderer *self,
    QPainter *p,
    const QString *elementId,
    const QRectF *bounds) {
  self->render(p, *elementId, *bounds);
}

//  void QSvgRenderer::repaintNeeded()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgRenderer13repaintNeededEv(QSvgRenderer *self) {
  self->repaintNeeded();
}

//  a Python function taken by a CuteQSvgRenderer, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgRenderer(
    QSvgRenderer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgRenderer *>(self)->take(key, call);
}

//  the method list moc wrote for QSvgRenderer, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSvgRenderer() {
  return &QSvgRenderer::staticMetaObject;
}

#endif  // !defined(QT_NO_SVGRENDERER)
