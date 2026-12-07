//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopenglpaintdevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopenglpaintdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <cstring>

//  A QOpenGLPaintDevicePrivate that Python can take functions over in. Every QOpenGLPaintDevicePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQOpenGLPaintDevicePrivateCall0)(const void *, int *);
typedef void (*CuteQOpenGLPaintDevicePrivateCall1)(const void *, int *);
class CuteQOpenGLPaintDevicePrivate : public QOpenGLPaintDevicePrivate {
public:
  using QOpenGLPaintDevicePrivate::QOpenGLPaintDevicePrivate;
  CuteQOpenGLPaintDevicePrivate(const QOpenGLPaintDevicePrivate & other) : QOpenGLPaintDevicePrivate(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN25QOpenGLPaintDevicePrivate10beginPaintEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN25QOpenGLPaintDevicePrivate8endPaintEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void QOpenGLPaintDevicePrivate::beginPaint()
  void beginPaint() override {
    if (taken[0]) {
      int handled = 0;
      CuteQOpenGLPaintDevicePrivateCall0 call = reinterpret_cast<CuteQOpenGLPaintDevicePrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QOpenGLPaintDevicePrivate::beginPaint();
  }

  //  void QOpenGLPaintDevicePrivate::endPaint()
  void endPaint() override {
    if (taken[1]) {
      int handled = 0;
      CuteQOpenGLPaintDevicePrivateCall1 call = reinterpret_cast<CuteQOpenGLPaintDevicePrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QOpenGLPaintDevicePrivate::endPaint();
  }
};

//  QOpenGLPaintDevicePrivate::QOpenGLPaintDevicePrivate(const QSize &size)
extern "C" Q_DECL_EXPORT
QOpenGLPaintDevicePrivate *ritual_ZN25QOpenGLPaintDevicePrivateC1ERK5QSize(
    const QSize *size) {
  return new CuteQOpenGLPaintDevicePrivate(*size);
}

//  QOpenGLPaintDevicePrivate::~QOpenGLPaintDevicePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QOpenGLPaintDevicePrivateD1Ev(
    QOpenGLPaintDevicePrivate *self) {
  delete self;
}

//  QOpenGLPaintDevicePrivate
//      *QOpenGLPaintDevicePrivate::get(QOpenGLPaintDevice *dev)
extern "C" Q_DECL_EXPORT
QOpenGLPaintDevicePrivate *ritual_ZN25QOpenGLPaintDevicePrivate3getEP18QOpenGLPaintDevice(
    QOpenGLPaintDevice *dev) {
  return QOpenGLPaintDevicePrivate::get(dev);
}

//  void QOpenGLPaintDevicePrivate::beginPaint()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QOpenGLPaintDevicePrivate10beginPaintEv(
    QOpenGLPaintDevicePrivate *self) {
  self->beginPaint();
}

//  void QOpenGLPaintDevicePrivate::endPaint()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QOpenGLPaintDevicePrivate8endPaintEv(
    QOpenGLPaintDevicePrivate *self) {
  self->endPaint();
}

//  a Python function taken by a CuteQOpenGLPaintDevicePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpenGLPaintDevicePrivate(
    QOpenGLPaintDevicePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpenGLPaintDevicePrivate *>(self)->take(key, call);
}

//  void QOpenGLPaintDevicePrivate::beginPaint()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QOpenGLPaintDevicePrivate10beginPaintEv(
    QOpenGLPaintDevicePrivate *self) {
  self->QOpenGLPaintDevicePrivate::beginPaint();
}

//  void QOpenGLPaintDevicePrivate::endPaint()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QOpenGLPaintDevicePrivate8endPaintEv(
    QOpenGLPaintDevicePrivate *self) {
  self->QOpenGLPaintDevicePrivate::endPaint();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QOpenGLPaintDevicePrivate::QOpenGLPaintDevicePrivate(const
//      QOpenGLPaintDevicePrivate &other)
extern "C" Q_DECL_EXPORT
QOpenGLPaintDevicePrivate *ritual_ZN25QOpenGLPaintDevicePrivateC1ERKS_(
    const QOpenGLPaintDevicePrivate *other) {
  return new CuteQOpenGLPaintDevicePrivate(*other);
}

//  reads the data member QSize QOpenGLPaintDevicePrivate::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_25QOpenGLPaintDevicePrivate4size(
    QOpenGLPaintDevicePrivate *self) {
  return &self->size;
}

//  writes the data member QSize QOpenGLPaintDevicePrivate::size
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLPaintDevicePrivate4size(
    QOpenGLPaintDevicePrivate *self,
    const QSize *value) {
  self->size = *value;
}

//  reads the data member QOpenGLContext * QOpenGLPaintDevicePrivate::ctx
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_get_25QOpenGLPaintDevicePrivate3ctx(
    QOpenGLPaintDevicePrivate *self) {
  return self->ctx;
}

//  writes the data member QOpenGLContext * QOpenGLPaintDevicePrivate::ctx
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLPaintDevicePrivate3ctx(
    QOpenGLPaintDevicePrivate *self,
    QOpenGLContext *value) {
  self->ctx = value;
}

//  reads the data member qreal QOpenGLPaintDevicePrivate::dpmx
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QOpenGLPaintDevicePrivate4dpmx(
    QOpenGLPaintDevicePrivate *self) {
  return self->dpmx;
}

//  writes the data member qreal QOpenGLPaintDevicePrivate::dpmx
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLPaintDevicePrivate4dpmx(
    QOpenGLPaintDevicePrivate *self,
    qreal value) {
  self->dpmx = value;
}

//  reads the data member qreal QOpenGLPaintDevicePrivate::dpmy
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QOpenGLPaintDevicePrivate4dpmy(
    QOpenGLPaintDevicePrivate *self) {
  return self->dpmy;
}

//  writes the data member qreal QOpenGLPaintDevicePrivate::dpmy
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLPaintDevicePrivate4dpmy(
    QOpenGLPaintDevicePrivate *self,
    qreal value) {
  self->dpmy = value;
}

//  reads the data member qreal QOpenGLPaintDevicePrivate::devicePixelRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QOpenGLPaintDevicePrivate16devicePixelRatio(
    QOpenGLPaintDevicePrivate *self) {
  return self->devicePixelRatio;
}

//  writes the data member qreal QOpenGLPaintDevicePrivate::devicePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLPaintDevicePrivate16devicePixelRatio(
    QOpenGLPaintDevicePrivate *self,
    qreal value) {
  self->devicePixelRatio = value;
}

//  reads the data member bool QOpenGLPaintDevicePrivate::flipped
extern "C" Q_DECL_EXPORT
bool ritual_get_25QOpenGLPaintDevicePrivate7flipped(
    QOpenGLPaintDevicePrivate *self) {
  return self->flipped;
}

//  writes the data member bool QOpenGLPaintDevicePrivate::flipped
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLPaintDevicePrivate7flipped(
    QOpenGLPaintDevicePrivate *self,
    bool value) {
  self->flipped = value;
}

//  reads the data member QPaintEngine * QOpenGLPaintDevicePrivate::engine
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_get_25QOpenGLPaintDevicePrivate6engine(
    QOpenGLPaintDevicePrivate *self) {
  return self->engine;
}

//  writes the data member QPaintEngine * QOpenGLPaintDevicePrivate::engine
extern "C" Q_DECL_EXPORT
void ritual_set_25QOpenGLPaintDevicePrivate6engine(
    QOpenGLPaintDevicePrivate *self,
    QPaintEngine *value) {
  self->engine = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGLPaintDevicePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLPaintDevicePrivate() {
  return new QMetaType(QMetaType::fromType<QOpenGLPaintDevicePrivate>());
}
