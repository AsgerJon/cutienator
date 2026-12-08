//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpaintengineex_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpaintengineex_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QPaintEngineExPrivate that Python can take functions over in. Every QPaintEngineExPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQPaintEngineExPrivateCall0)(const void *, int *);
typedef void * (*CuteQPaintEngineExPrivateCall1)(const void *, int *);
typedef void * (*CuteQPaintEngineExPrivateCall2)(const void *, int *);
class CuteQPaintEngineExPrivate : public QPaintEngineExPrivate {
public:
  using QPaintEngineExPrivate::QPaintEngineExPrivate;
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
      CuteQPaintEngineExPrivateCall0 call = reinterpret_cast<CuteQPaintEngineExPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QPaintEnginePrivate::systemStateChanged();
  }

  //  QPaintEngine *QPaintEnginePrivate::aggregateEngine()
  QPaintEngine *aggregateEngine() override {
    if (taken[1]) {
      int handled = 0;
      CuteQPaintEngineExPrivateCall1 call = reinterpret_cast<CuteQPaintEngineExPrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPaintEngine *>(given);
    }
    return QPaintEnginePrivate::aggregateEngine();
  }

  //  Qt::HANDLE QPaintEnginePrivate::nativeHandle()
  Qt::HANDLE nativeHandle() override {
    if (taken[2]) {
      int handled = 0;
      CuteQPaintEngineExPrivateCall2 call = reinterpret_cast<CuteQPaintEngineExPrivateCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<Qt::HANDLE>(given);
    }
    return QPaintEnginePrivate::nativeHandle();
  }
};

//  QPaintEngineEx *QPaintEngineExPrivate::q_func()
extern "C" Q_DECL_EXPORT
QPaintEngineEx *ritual_ZN21QPaintEngineExPrivate6q_funcEv(
    QPaintEngineExPrivate *self) {
  return self->q_func();
}

//  const QPaintEngineEx *QPaintEngineExPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QPaintEngineEx *ritual_ZNK21QPaintEngineExPrivate6q_funcEv(
    const QPaintEngineExPrivate *self) {
  return self->q_func();
}

//  QPaintEngineExPrivate::QPaintEngineExPrivate()
extern "C" Q_DECL_EXPORT
QPaintEngineExPrivate *ritual_ZN21QPaintEngineExPrivateC1Ev() {
  return new CuteQPaintEngineExPrivate();
}

//  QPaintEngineExPrivate::~QPaintEngineExPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPaintEngineExPrivateD1Ev(QPaintEngineExPrivate *self) {
  delete self;
}

//  void QPaintEngineExPrivate::replayClipOperations()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPaintEngineExPrivate20replayClipOperationsEv(
    QPaintEngineExPrivate *self) {
  self->replayClipOperations();
}

//  bool QPaintEngineExPrivate::hasClipOperations() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QPaintEngineExPrivate17hasClipOperationsEv(
    const QPaintEngineExPrivate *self) {
  return self->hasClipOperations();
}

//  a Python function taken by a CuteQPaintEngineExPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPaintEngineExPrivate(
    QPaintEngineExPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPaintEngineExPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qpen.h>
#include <QtCore/qrect.h>

//  reads the data member StrokeHandler *
//      QPaintEngineExPrivate::strokeHandler
extern "C" Q_DECL_EXPORT
StrokeHandler *ritual_get_21QPaintEngineExPrivate13strokeHandler(
    QPaintEngineExPrivate *self) {
  return self->strokeHandler;
}

//  writes the data member StrokeHandler *
//      QPaintEngineExPrivate::strokeHandler
extern "C" Q_DECL_EXPORT
void ritual_set_21QPaintEngineExPrivate13strokeHandler(
    QPaintEngineExPrivate *self,
    StrokeHandler *value) {
  self->strokeHandler = value;
}

//  reads the data member QStrokerOps * QPaintEngineExPrivate::activeStroker
extern "C" Q_DECL_EXPORT
QStrokerOps *ritual_get_21QPaintEngineExPrivate13activeStroker(
    QPaintEngineExPrivate *self) {
  return self->activeStroker;
}

//  writes the data member QStrokerOps * QPaintEngineExPrivate::activeStroker
extern "C" Q_DECL_EXPORT
void ritual_set_21QPaintEngineExPrivate13activeStroker(
    QPaintEngineExPrivate *self,
    QStrokerOps *value) {
  self->activeStroker = value;
}

//  reads the data member QPen QPaintEngineExPrivate::strokerPen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_21QPaintEngineExPrivate10strokerPen(
    QPaintEngineExPrivate *self) {
  return &self->strokerPen;
}

//  writes the data member QPen QPaintEngineExPrivate::strokerPen
extern "C" Q_DECL_EXPORT
void ritual_set_21QPaintEngineExPrivate10strokerPen(
    QPaintEngineExPrivate *self,
    const QPen *value) {
  self->strokerPen = *value;
}

//  reads the data member QRect QPaintEngineExPrivate::exDeviceRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_21QPaintEngineExPrivate12exDeviceRect(
    QPaintEngineExPrivate *self) {
  return &self->exDeviceRect;
}

//  writes the data member QRect QPaintEngineExPrivate::exDeviceRect
extern "C" Q_DECL_EXPORT
void ritual_set_21QPaintEngineExPrivate12exDeviceRect(
    QPaintEngineExPrivate *self,
    const QRect *value) {
  self->exDeviceRect = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPaintEngineExPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPaintEngineExPrivate() {
  return new QMetaType(QMetaType::fromType<QPaintEngineExPrivate>());
}
