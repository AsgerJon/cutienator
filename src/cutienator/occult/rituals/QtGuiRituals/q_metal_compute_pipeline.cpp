//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(metal)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhimetal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QMetalComputePipeline that Python can take functions over in. Every QMetalComputePipeline
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQMetalComputePipelineCall0)(const void *, int *);
typedef bool (*CuteQMetalComputePipelineCall1)(const void *, int *);
typedef int (*CuteQMetalComputePipelineCall2)(const void *, int *);
class CuteQMetalComputePipeline : public QMetalComputePipeline {
public:
  using QMetalComputePipeline::QMetalComputePipeline;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QRhiComputePipeline6createEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QMetalComputePipeline::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQMetalComputePipelineCall0 call = reinterpret_cast<CuteQMetalComputePipelineCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QMetalComputePipeline::destroy();
  }

  //  bool QMetalComputePipeline::create()
  bool create() override {
    if (taken[1]) {
      int handled = 0;
      CuteQMetalComputePipelineCall1 call = reinterpret_cast<CuteQMetalComputePipelineCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QMetalComputePipeline::create();
  }

  //  QRhiResource::Type QRhiComputePipeline::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQMetalComputePipelineCall2 call = reinterpret_cast<CuteQMetalComputePipelineCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiComputePipeline::resourceType();
  }
};

//  void QMetalComputePipeline::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMetalComputePipeline7destroyEv(
    QMetalComputePipeline *self) {
  self->destroy();
}

//  bool QMetalComputePipeline::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QMetalComputePipeline6createEv(QMetalComputePipeline *self) {
  return self->create();
}

//  a Python function taken by a CuteQMetalComputePipeline, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMetalComputePipeline(
    QMetalComputePipeline *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMetalComputePipeline *>(self)->take(key, call);
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal)

//  reads the data member QMetalComputePipelineData *
//      QMetalComputePipeline::d
extern "C" Q_DECL_EXPORT
QMetalComputePipelineData *ritual_get_21QMetalComputePipeline1d(
    QMetalComputePipeline *self) {
  return self->d;
}

//  writes the data member QMetalComputePipelineData *
//      QMetalComputePipeline::d
extern "C" Q_DECL_EXPORT
void ritual_set_21QMetalComputePipeline1d(
    QMetalComputePipeline *self,
    QMetalComputePipelineData *value) {
  self->d = value;
}

//  reads the data member uint QMetalComputePipeline::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_21QMetalComputePipeline10generation(
    QMetalComputePipeline *self) {
  return self->generation;
}

//  writes the data member uint QMetalComputePipeline::generation
extern "C" Q_DECL_EXPORT
void ritual_set_21QMetalComputePipeline10generation(
    QMetalComputePipeline *self,
    uint value) {
  self->generation = value;
}

//  reads the data member int QMetalComputePipeline::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
int ritual_get_21QMetalComputePipeline19lastActiveFrameSlot(
    QMetalComputePipeline *self) {
  return self->lastActiveFrameSlot;
}

//  writes the data member int QMetalComputePipeline::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
void ritual_set_21QMetalComputePipeline19lastActiveFrameSlot(
    QMetalComputePipeline *self,
    int value) {
  self->lastActiveFrameSlot = value;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal)

//  the QMetaType of QMetalComputePipeline, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetalComputePipeline() {
  return new QMetaType(QMetaType::fromType<QMetalComputePipeline>());
}

#endif  // QT_CONFIG(metal)
