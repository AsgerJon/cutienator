//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qpicture.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_PICTURE)
#include <QtGui/qpicture.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <cstring>

//  Only a class built on QPicture may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQPicture : QPicture {
  using QPicture::metric;
};

//  A QPicture that Python can take functions over in. Every QPicture
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_PICTURE)
typedef int (*CuteQPictureCall0)(const void *, int *);
#endif  // !defined(QT_NO_PICTURE)
#if !defined(QT_NO_PICTURE)
typedef void (*CuteQPictureCall1)(const void *, const char *, uint, int *);
#endif  // !defined(QT_NO_PICTURE)
#if !defined(QT_NO_PICTURE)
typedef void * (*CuteQPictureCall2)(const void *, int *);
#endif  // !defined(QT_NO_PICTURE)
#if !defined(QT_NO_PICTURE)
typedef int (*CuteQPictureCall3)(const void *, int, int *);
#endif  // !defined(QT_NO_PICTURE)
typedef void (*CuteQPictureCall4)(const void *, QPainter *, int *);
typedef void * (*CuteQPictureCall5)(const void *, QPoint *, int *);
typedef void * (*CuteQPictureCall6)(const void *, int *);
class CuteQPicture : public QPicture {
public:
  using QPicture::QPicture;
  CuteQPicture(const QPicture & other) : QPicture(other) {}
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_PICTURE)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_PICTURE)
#if !defined(QT_NO_PICTURE)
    if (!std::strcmp(key, "_ZN8QPicture7setDataEPKcj")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_PICTURE)
#if !defined(QT_NO_PICTURE)
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_PICTURE)
#if !defined(QT_NO_PICTURE)
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_PICTURE)
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[6] = call;
      return true;
    }
    return false;
  }

#if !defined(QT_NO_PICTURE)
  //  int QPicture::devType() const
  int devType() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPictureCall0 cuteCall = reinterpret_cast<CuteQPictureCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPicture::devType();
  }
#endif  // !defined(QT_NO_PICTURE)

#if !defined(QT_NO_PICTURE)
  //  void QPicture::setData(const char *data, uint size)
  void setData(const char *data, uint size) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPictureCall1 cuteCall = reinterpret_cast<CuteQPictureCall1>(taken[1]);
      cuteCall(this, data, size, &cuteHandled);
      if (cuteHandled) return;
    }
    QPicture::setData(data, size);
  }
#endif  // !defined(QT_NO_PICTURE)

#if !defined(QT_NO_PICTURE)
  //  QPaintEngine *QPicture::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPictureCall2 cuteCall = reinterpret_cast<CuteQPictureCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QPicture::paintEngine();
  }
#endif  // !defined(QT_NO_PICTURE)

#if !defined(QT_NO_PICTURE)
  //  int QPicture::metric(PaintDeviceMetric m) const
  int metric(QPaintDevice::PaintDeviceMetric m) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPictureCall3 cuteCall = reinterpret_cast<CuteQPictureCall3>(taken[3]);
      int cuteGiven = cuteCall(this, static_cast<int>(m), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPicture::metric(m);
  }
#endif  // !defined(QT_NO_PICTURE)

  //  void QPaintDevice::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPictureCall4 cuteCall = reinterpret_cast<CuteQPictureCall4>(taken[4]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QPaintDevice::initPainter(painter);
  }

  //  QPaintDevice *QPaintDevice::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPictureCall5 cuteCall = reinterpret_cast<CuteQPictureCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QPaintDevice::redirected(offset);
  }

  //  QPainter *QPaintDevice::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPictureCall6 cuteCall = reinterpret_cast<CuteQPictureCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QPaintDevice::sharedPainter();
  }
};

//  QPicturePrivate *QPicture::d_func()
extern "C" Q_DECL_EXPORT
QPicturePrivate *ritual_ZN8QPicture6d_funcEv(QPicture *self) {
  return self->d_func();
}

//  const QPicturePrivate *QPicture::d_func() const
extern "C" Q_DECL_EXPORT
const QPicturePrivate *ritual_ZNK8QPicture6d_funcEv(const QPicture *self) {
  return self->d_func();
}

//  QPicture::QPicture(int formatVersion)
extern "C" Q_DECL_EXPORT
QPicture *ritual_ZN8QPictureC1Ei(int formatVersion) {
  return new CuteQPicture(formatVersion);
}

//  QPicture::QPicture(const QPicture &a0)
extern "C" Q_DECL_EXPORT
QPicture *ritual_ZN8QPictureC1ERKS_(const QPicture *a0) {
  return new CuteQPicture(*a0);
}

//  QPicture::~QPicture()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPictureD1Ev(QPicture *self) {
  delete self;
}

//  bool QPicture::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QPicture6isNullEv(const QPicture *self) {
  return self->isNull();
}

//  int QPicture::devType() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QPicture7devTypeEv(const QPicture *self) {
  return self->devType();
}

//  uint QPicture::size() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK8QPicture4sizeEv(const QPicture *self) {
  return self->size();
}

//  const char *QPicture::data() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK8QPicture4dataEv(const QPicture *self) {
  return self->data();
}

//  void QPicture::setData(const char *data, uint size)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPicture7setDataEPKcj(
    QPicture *self,
    const char *data,
    uint size) {
  self->setData(data, size);
}

//  bool QPicture::play(QPainter *p)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QPicture4playEP8QPainter(QPicture *self, QPainter *p) {
  return self->play(p);
}

//  bool QPicture::load(QIODevice *dev)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QPicture4loadEP9QIODevice(QPicture *self, QIODevice *dev) {
  return self->load(dev);
}

//  bool QPicture::load(const QString &fileName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QPicture4loadERK7QString(
    QPicture *self,
    const QString *fileName) {
  return self->load(*fileName);
}

//  bool QPicture::save(QIODevice *dev)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QPicture4saveEP9QIODevice(QPicture *self, QIODevice *dev) {
  return self->save(dev);
}

//  bool QPicture::save(const QString &fileName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QPicture4saveERK7QString(
    QPicture *self,
    const QString *fileName) {
  return self->save(*fileName);
}

//  QRect QPicture::boundingRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK8QPicture12boundingRectEv(const QPicture *self) {
  return new QRect(self->boundingRect());
}

//  void QPicture::setBoundingRect(const QRect &r)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPicture15setBoundingRectERK5QRect(
    QPicture *self,
    const QRect *r) {
  self->setBoundingRect(*r);
}

//  QPicture &QPicture::operator=(const QPicture &p)
extern "C" Q_DECL_EXPORT
QPicture *ritual_ZN8QPictureaSERKS_(QPicture *self, const QPicture *p) {
  return &(self->operator=(*p));
}

//  QPicture &QPicture::operator=(QPicture &&other)
extern "C" Q_DECL_EXPORT
QPicture *ritual_ZN8QPictureaSEOS_(QPicture *self, QPicture *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QPicture::swap(QPicture &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPicture4swapERS_(QPicture *self, QPicture *other) {
  self->swap(*other);
}

//  void QPicture::detach()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPicture6detachEv(QPicture *self) {
  self->detach();
}

//  bool QPicture::isDetached() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QPicture10isDetachedEv(const QPicture *self) {
  return self->isDetached();
}

//  QDataStream &operator<<(QDataStream &in, const QPicture &p)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK8QPicture(
    QDataStream *in,
    const QPicture *p) {
  return &(operator<<(*in, *p));
}

//  QDataStream &operator>>(QDataStream &in, QPicture &p)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR8QPicture(
    QDataStream *in,
    QPicture *p) {
  return &(operator>>(*in, *p));
}

//  QPaintEngine *QPicture::paintEngine() const
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_ZNK8QPicture11paintEngineEv(const QPicture *self) {
  return self->paintEngine();
}

//  QPicture::QPicture(QPicturePrivate &data)
extern "C" Q_DECL_EXPORT
QPicture *ritual_ZN8QPictureC1ER15QPicturePrivate(QPicturePrivate *data) {
  return new CuteQPicture(*data);
}

//  int QPicture::metric(PaintDeviceMetric m) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QPicture6metricEN12QPaintDevice17PaintDeviceMetricE(
    const QPicture *self,
    QPaintDevice::PaintDeviceMetric m) {
  return self->metric(m);
}

//  bool QPicture::exec(QPainter *p, QDataStream &ds, int i)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QPicture4execEP8QPainterR11QDataStreami(
    QPicture *self,
    QPainter *p,
    QDataStream *ds,
    int i) {
  return self->exec(p, *ds, i);
}

//  DataPtr &QPicture::data_ptr()
extern "C" Q_DECL_EXPORT
QPicture::DataPtr *ritual_ZN8QPicture8data_ptrEv(QPicture *self) {
  return &(self->data_ptr());
}

//  a Python function taken by a CuteQPicture, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPicture(QPicture *self, const char *key, void *call) {
  return static_cast<CuteQPicture *>(self)->take(key, call);
}

//  int QPicture::devType() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK8QPicture7devTypeEv(const QPicture *self) {
  return self->QPicture::devType();
}

//  QPaintEngine *QPicture::paintEngine() const
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_own_ZNK8QPicture11paintEngineEv(const QPicture *self) {
  return self->QPicture::paintEngine();
}

//  int QPicture::metric(PaintDeviceMetric m) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK8QPicture6metricEN12QPaintDevice17PaintDeviceMetricE(
    const QPicture *self,
    QPaintDevice::PaintDeviceMetric m) {
  return static_cast<const OwnQPicture *>(self)->OwnQPicture::metric(m);
}

#endif  // !defined(QT_NO_PICTURE)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_PICTURE)

//  void QPicture::setData(const char *data, uint size)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QPicture7setDataEPKcj(
    QPicture *self,
    const char *data,
    uint size) {
  self->QPicture::setData(data, size);
}

//  the QMetaType of QPicture, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPicture() {
  return new QMetaType(QMetaType::fromType<QPicture>());
}

#endif  // !defined(QT_NO_PICTURE)
