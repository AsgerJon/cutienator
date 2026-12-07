//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpaintengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/qpaintengine.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpaintengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtransform.h>
#include <QtGui/qregion.h>
#include <QtCore/qpoint.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QPaintEnginePrivate that Python can take functions over in. Every QPaintEnginePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQPaintEnginePrivateCall0)(const void *, int *);
typedef void * (*CuteQPaintEnginePrivateCall1)(const void *, int *);
typedef void * (*CuteQPaintEnginePrivateCall2)(const void *, int *);
class CuteQPaintEnginePrivate : public QPaintEnginePrivate {
public:
  using QPaintEnginePrivate::QPaintEnginePrivate;
  CuteQPaintEnginePrivate(const QPaintEnginePrivate & other) : QPaintEnginePrivate(other) {}
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QPaintEnginePrivate18systemStateChangedEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPaintEnginePrivate15aggregateEngineEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPaintEnginePrivate12nativeHandleEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QPaintEnginePrivate::systemStateChanged()
  void systemStateChanged() override {
    if (taken[0]) {
      int handled = 0;
      CuteQPaintEnginePrivateCall0 call = reinterpret_cast<CuteQPaintEnginePrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QPaintEnginePrivate::systemStateChanged();
  }

  //  QPaintEngine *QPaintEnginePrivate::aggregateEngine()
  QPaintEngine *aggregateEngine() override {
    if (taken[1]) {
      int handled = 0;
      CuteQPaintEnginePrivateCall1 call = reinterpret_cast<CuteQPaintEnginePrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPaintEngine *>(given);
    }
    return QPaintEnginePrivate::aggregateEngine();
  }

  //  Qt::HANDLE QPaintEnginePrivate::nativeHandle()
  Qt::HANDLE nativeHandle() override {
    if (taken[2]) {
      int handled = 0;
      CuteQPaintEnginePrivateCall2 call = reinterpret_cast<CuteQPaintEnginePrivateCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<Qt::HANDLE>(given);
    }
    return QPaintEnginePrivate::nativeHandle();
  }
};

//  QPaintEngine *QPaintEnginePrivate::q_func()
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_ZN19QPaintEnginePrivate6q_funcEv(
    QPaintEnginePrivate *self) {
  return self->q_func();
}

//  const QPaintEngine *QPaintEnginePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QPaintEngine *ritual_ZNK19QPaintEnginePrivate6q_funcEv(
    const QPaintEnginePrivate *self) {
  return self->q_func();
}

//  QPaintEnginePrivate::QPaintEnginePrivate()
extern "C" Q_DECL_EXPORT
QPaintEnginePrivate *ritual_ZN19QPaintEnginePrivateC1Ev() {
  return new CuteQPaintEnginePrivate();
}

//  QPaintEnginePrivate::~QPaintEnginePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPaintEnginePrivateD1Ev(QPaintEnginePrivate *self) {
  delete self;
}

//  void QPaintEnginePrivate::updateSystemClip()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPaintEnginePrivate16updateSystemClipEv(
    QPaintEnginePrivate *self) {
  self->updateSystemClip();
}

//  void QPaintEnginePrivate::setSystemTransform(const QTransform &xform)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPaintEnginePrivate18setSystemTransformERK10QTransform(
    QPaintEnginePrivate *self,
    const QTransform *xform) {
  self->setSystemTransform(*xform);
}

//  void QPaintEnginePrivate::setSystemViewport(const QRegion &region)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPaintEnginePrivate17setSystemViewportERK7QRegion(
    QPaintEnginePrivate *self,
    const QRegion *region) {
  self->setSystemViewport(*region);
}

//  void QPaintEnginePrivate::setSystemTransformAndViewport(const QTransform
//      &xform, const QRegion &region)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPaintEnginePrivate29setSystemTransformAndViewportERK10QTransformRK7QRegion(
    QPaintEnginePrivate *self,
    const QTransform *xform,
    const QRegion *region) {
  self->setSystemTransformAndViewport(*xform, *region);
}

//  void QPaintEnginePrivate::systemStateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPaintEnginePrivate18systemStateChangedEv(
    QPaintEnginePrivate *self) {
  self->systemStateChanged();
}

//  void QPaintEnginePrivate::drawBoxTextItem(const QPointF &p, const
//      QTextItemInt &ti)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPaintEnginePrivate15drawBoxTextItemERK7QPointFRK12QTextItemInt(
    QPaintEnginePrivate *self,
    const QPointF *p,
    const QTextItemInt *ti) {
  self->drawBoxTextItem(*p, *ti);
}

//  QPaintEnginePrivate *QPaintEnginePrivate::get(QPaintEngine *paintEngine)
extern "C" Q_DECL_EXPORT
QPaintEnginePrivate *ritual_ZN19QPaintEnginePrivate3getEP12QPaintEngine(
    QPaintEngine *paintEngine) {
  return QPaintEnginePrivate::get(paintEngine);
}

//  QPaintEngine *QPaintEnginePrivate::aggregateEngine()
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_ZN19QPaintEnginePrivate15aggregateEngineEv(
    QPaintEnginePrivate *self) {
  return self->aggregateEngine();
}

//  Qt::HANDLE QPaintEnginePrivate::nativeHandle()
extern "C" Q_DECL_EXPORT
Qt::HANDLE ritual_ZN19QPaintEnginePrivate12nativeHandleEv(
    QPaintEnginePrivate *self) {
  return self->nativeHandle();
}

//  a Python function taken by a CuteQPaintEnginePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPaintEnginePrivate(
    QPaintEnginePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPaintEnginePrivate *>(self)->take(key, call);
}

//  void QPaintEnginePrivate::systemStateChanged()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QPaintEnginePrivate18systemStateChangedEv(
    QPaintEnginePrivate *self) {
  self->QPaintEnginePrivate::systemStateChanged();
}

//  QPaintEngine *QPaintEnginePrivate::aggregateEngine()
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_own_ZN19QPaintEnginePrivate15aggregateEngineEv(
    QPaintEnginePrivate *self) {
  return self->QPaintEnginePrivate::aggregateEngine();
}

//  Qt::HANDLE QPaintEnginePrivate::nativeHandle()
extern "C" Q_DECL_EXPORT
Qt::HANDLE ritual_own_ZN19QPaintEnginePrivate12nativeHandleEv(
    QPaintEnginePrivate *self) {
  return self->QPaintEnginePrivate::nativeHandle();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  QPaintEnginePrivate::QPaintEnginePrivate(const QPaintEnginePrivate
//      &other)
extern "C" Q_DECL_EXPORT
QPaintEnginePrivate *ritual_ZN19QPaintEnginePrivateC1ERKS_(
    const QPaintEnginePrivate *other) {
  return new CuteQPaintEnginePrivate(*other);
}

//  reads the data member QPaintDevice * QPaintEnginePrivate::pdev
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_get_19QPaintEnginePrivate4pdev(
    QPaintEnginePrivate *self) {
  return self->pdev;
}

//  writes the data member QPaintDevice * QPaintEnginePrivate::pdev
extern "C" Q_DECL_EXPORT
void ritual_set_19QPaintEnginePrivate4pdev(
    QPaintEnginePrivate *self,
    QPaintDevice *value) {
  self->pdev = value;
}

//  reads the data member QPaintEngine * QPaintEnginePrivate::q_ptr
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_get_19QPaintEnginePrivate5q_ptr(
    QPaintEnginePrivate *self) {
  return self->q_ptr;
}

//  writes the data member QPaintEngine * QPaintEnginePrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_19QPaintEnginePrivate5q_ptr(
    QPaintEnginePrivate *self,
    QPaintEngine *value) {
  self->q_ptr = value;
}

//  reads the data member QRegion QPaintEnginePrivate::baseSystemClip
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_19QPaintEnginePrivate14baseSystemClip(
    QPaintEnginePrivate *self) {
  return &self->baseSystemClip;
}

//  writes the data member QRegion QPaintEnginePrivate::baseSystemClip
extern "C" Q_DECL_EXPORT
void ritual_set_19QPaintEnginePrivate14baseSystemClip(
    QPaintEnginePrivate *self,
    const QRegion *value) {
  self->baseSystemClip = *value;
}

//  reads the data member QRegion QPaintEnginePrivate::systemClip
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_19QPaintEnginePrivate10systemClip(
    QPaintEnginePrivate *self) {
  return &self->systemClip;
}

//  writes the data member QRegion QPaintEnginePrivate::systemClip
extern "C" Q_DECL_EXPORT
void ritual_set_19QPaintEnginePrivate10systemClip(
    QPaintEnginePrivate *self,
    const QRegion *value) {
  self->systemClip = *value;
}

//  reads the data member QRect QPaintEnginePrivate::systemRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_19QPaintEnginePrivate10systemRect(
    QPaintEnginePrivate *self) {
  return &self->systemRect;
}

//  writes the data member QRect QPaintEnginePrivate::systemRect
extern "C" Q_DECL_EXPORT
void ritual_set_19QPaintEnginePrivate10systemRect(
    QPaintEnginePrivate *self,
    const QRect *value) {
  self->systemRect = *value;
}

//  reads the data member QRegion QPaintEnginePrivate::systemViewport
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_19QPaintEnginePrivate14systemViewport(
    QPaintEnginePrivate *self) {
  return &self->systemViewport;
}

//  writes the data member QRegion QPaintEnginePrivate::systemViewport
extern "C" Q_DECL_EXPORT
void ritual_set_19QPaintEnginePrivate14systemViewport(
    QPaintEnginePrivate *self,
    const QRegion *value) {
  self->systemViewport = *value;
}

//  reads the data member QTransform QPaintEnginePrivate::systemTransform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_19QPaintEnginePrivate15systemTransform(
    QPaintEnginePrivate *self) {
  return &self->systemTransform;
}

//  writes the data member QTransform QPaintEnginePrivate::systemTransform
extern "C" Q_DECL_EXPORT
void ritual_set_19QPaintEnginePrivate15systemTransform(
    QPaintEnginePrivate *self,
    const QTransform *value) {
  self->systemTransform = *value;
}

//  reads the data member QPaintDevice *
//      QPaintEnginePrivate::currentClipDevice
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_get_19QPaintEnginePrivate17currentClipDevice(
    QPaintEnginePrivate *self) {
  return self->currentClipDevice;
}

//  writes the data member QPaintDevice *
//      QPaintEnginePrivate::currentClipDevice
extern "C" Q_DECL_EXPORT
void ritual_set_19QPaintEnginePrivate17currentClipDevice(
    QPaintEnginePrivate *self,
    QPaintDevice *value) {
  self->currentClipDevice = value;
}

//  reads the data member uint QPaintEnginePrivate::hasSystemTransform
extern "C" Q_DECL_EXPORT
uint ritual_get_19QPaintEnginePrivate18hasSystemTransform(
    QPaintEnginePrivate *self) {
  return self->hasSystemTransform;
}

//  writes the data member uint QPaintEnginePrivate::hasSystemTransform
extern "C" Q_DECL_EXPORT
void ritual_set_19QPaintEnginePrivate18hasSystemTransform(
    QPaintEnginePrivate *self,
    uint value) {
  self->hasSystemTransform = value;
}

//  reads the data member uint QPaintEnginePrivate::hasSystemViewport
extern "C" Q_DECL_EXPORT
uint ritual_get_19QPaintEnginePrivate17hasSystemViewport(
    QPaintEnginePrivate *self) {
  return self->hasSystemViewport;
}

//  writes the data member uint QPaintEnginePrivate::hasSystemViewport
extern "C" Q_DECL_EXPORT
void ritual_set_19QPaintEnginePrivate17hasSystemViewport(
    QPaintEnginePrivate *self,
    uint value) {
  self->hasSystemViewport = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPaintEnginePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPaintEnginePrivate() {
  return new QMetaType(QMetaType::fromType<QPaintEnginePrivate>());
}
