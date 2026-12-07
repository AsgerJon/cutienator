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

//  A QMetalGraphicsPipeline that Python can take functions over in. Every QMetalGraphicsPipeline
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQMetalGraphicsPipelineCall0)(const void *, int *);
typedef bool (*CuteQMetalGraphicsPipelineCall1)(const void *, int *);
typedef int (*CuteQMetalGraphicsPipelineCall2)(const void *, int *);
class CuteQMetalGraphicsPipeline : public QMetalGraphicsPipeline {
public:
  using QMetalGraphicsPipeline::QMetalGraphicsPipeline;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRhiGraphicsPipeline6createEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QMetalGraphicsPipeline::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQMetalGraphicsPipelineCall0 call = reinterpret_cast<CuteQMetalGraphicsPipelineCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QMetalGraphicsPipeline::destroy();
  }

  //  bool QMetalGraphicsPipeline::create()
  bool create() override {
    if (taken[1]) {
      int handled = 0;
      CuteQMetalGraphicsPipelineCall1 call = reinterpret_cast<CuteQMetalGraphicsPipelineCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QMetalGraphicsPipeline::create();
  }

  //  QRhiResource::Type QRhiGraphicsPipeline::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQMetalGraphicsPipelineCall2 call = reinterpret_cast<CuteQMetalGraphicsPipelineCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiGraphicsPipeline::resourceType();
  }
};

//  void QMetalGraphicsPipeline::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QMetalGraphicsPipeline7destroyEv(
    QMetalGraphicsPipeline *self) {
  self->destroy();
}

//  bool QMetalGraphicsPipeline::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QMetalGraphicsPipeline6createEv(
    QMetalGraphicsPipeline *self) {
  return self->create();
}

//  a Python function taken by a CuteQMetalGraphicsPipeline, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMetalGraphicsPipeline(
    QMetalGraphicsPipeline *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMetalGraphicsPipeline *>(self)->take(key, call);
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal)

//  reads the data member QMetalGraphicsPipelineData *
//      QMetalGraphicsPipeline::d
extern "C" Q_DECL_EXPORT
QMetalGraphicsPipelineData *ritual_get_22QMetalGraphicsPipeline1d(
    QMetalGraphicsPipeline *self) {
  return self->d;
}

//  writes the data member QMetalGraphicsPipelineData *
//      QMetalGraphicsPipeline::d
extern "C" Q_DECL_EXPORT
void ritual_set_22QMetalGraphicsPipeline1d(
    QMetalGraphicsPipeline *self,
    QMetalGraphicsPipelineData *value) {
  self->d = value;
}

//  reads the data member uint QMetalGraphicsPipeline::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_22QMetalGraphicsPipeline10generation(
    QMetalGraphicsPipeline *self) {
  return self->generation;
}

//  writes the data member uint QMetalGraphicsPipeline::generation
extern "C" Q_DECL_EXPORT
void ritual_set_22QMetalGraphicsPipeline10generation(
    QMetalGraphicsPipeline *self,
    uint value) {
  self->generation = value;
}

//  reads the data member int QMetalGraphicsPipeline::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
int ritual_get_22QMetalGraphicsPipeline19lastActiveFrameSlot(
    QMetalGraphicsPipeline *self) {
  return self->lastActiveFrameSlot;
}

//  writes the data member int QMetalGraphicsPipeline::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
void ritual_set_22QMetalGraphicsPipeline19lastActiveFrameSlot(
    QMetalGraphicsPipeline *self,
    int value) {
  self->lastActiveFrameSlot = value;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal)

//  the QMetaType of QMetalGraphicsPipeline, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetalGraphicsPipeline() {
  return new QMetaType(QMetaType::fromType<QMetalGraphicsPipeline>());
}

#endif  // QT_CONFIG(metal)
