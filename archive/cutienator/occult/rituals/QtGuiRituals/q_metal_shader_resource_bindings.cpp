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

//  A QMetalShaderResourceBindings that Python can take functions over in. Every QMetalShaderResourceBindings
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQMetalShaderResourceBindingsCall0)(const void *, int *);
typedef bool (*CuteQMetalShaderResourceBindingsCall1)(const void *, int *);
typedef void (*CuteQMetalShaderResourceBindingsCall2)(const void *, int, int *);
typedef int (*CuteQMetalShaderResourceBindingsCall3)(const void *, int *);
class CuteQMetalShaderResourceBindings : public QMetalShaderResourceBindings {
public:
  using QMetalShaderResourceBindings::QMetalShaderResourceBindings;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QRhiShaderResourceBindings6createEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QRhiShaderResourceBindings15updateResourcesE6QFlagsINS_10UpdateFlagEE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  void QMetalShaderResourceBindings::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQMetalShaderResourceBindingsCall0 call = reinterpret_cast<CuteQMetalShaderResourceBindingsCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QMetalShaderResourceBindings::destroy();
  }

  //  bool QMetalShaderResourceBindings::create()
  bool create() override {
    if (taken[1]) {
      int handled = 0;
      CuteQMetalShaderResourceBindingsCall1 call = reinterpret_cast<CuteQMetalShaderResourceBindingsCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QMetalShaderResourceBindings::create();
  }

  //  void QMetalShaderResourceBindings::updateResources(UpdateFlags flags)
  void updateResources(
      QRhiShaderResourceBindings::UpdateFlags flags) override {
    if (taken[2]) {
      int handled = 0;
      CuteQMetalShaderResourceBindingsCall2 call = reinterpret_cast<CuteQMetalShaderResourceBindingsCall2>(taken[2]);
      call(this, static_cast<int>(flags.toInt()), &handled);
      if (handled) return;
    }
    QMetalShaderResourceBindings::updateResources(flags);
  }

  //  QRhiResource::Type QRhiShaderResourceBindings::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQMetalShaderResourceBindingsCall3 call = reinterpret_cast<CuteQMetalShaderResourceBindingsCall3>(taken[3]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiShaderResourceBindings::resourceType();
  }
};

//  void QMetalShaderResourceBindings::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QMetalShaderResourceBindings7destroyEv(
    QMetalShaderResourceBindings *self) {
  self->destroy();
}

//  bool QMetalShaderResourceBindings::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QMetalShaderResourceBindings6createEv(
    QMetalShaderResourceBindings *self) {
  return self->create();
}

//  void QMetalShaderResourceBindings::updateResources(UpdateFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QMetalShaderResourceBindings15updateResourcesE6QFlagsIN26QRhiShaderResourceBindings10UpdateFlagEE(
    QMetalShaderResourceBindings *self,
    int flags) {
  self->updateResources(
      QFlags<QRhiShaderResourceBindings::UpdateFlag>::fromInt(flags));
}

//  a Python function taken by a CuteQMetalShaderResourceBindings, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMetalShaderResourceBindings(
    QMetalShaderResourceBindings *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMetalShaderResourceBindings *>(self)->take(key, call);
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal)

//  reads the data member int QMetalShaderResourceBindings::maxBinding
extern "C" Q_DECL_EXPORT
int ritual_get_28QMetalShaderResourceBindings10maxBinding(
    QMetalShaderResourceBindings *self) {
  return self->maxBinding;
}

//  writes the data member int QMetalShaderResourceBindings::maxBinding
extern "C" Q_DECL_EXPORT
void ritual_set_28QMetalShaderResourceBindings10maxBinding(
    QMetalShaderResourceBindings *self,
    int value) {
  self->maxBinding = value;
}

//  reads the data member QMetalGraphicsPipeline *
//      QMetalShaderResourceBindings::lastUsedGraphicsPipeline
extern "C" Q_DECL_EXPORT
QMetalGraphicsPipeline *ritual_get_28QMetalShaderResourceBindings24lastUsedGraphicsPipeline(
    QMetalShaderResourceBindings *self) {
  return self->lastUsedGraphicsPipeline;
}

//  writes the data member QMetalGraphicsPipeline *
//      QMetalShaderResourceBindings::lastUsedGraphicsPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_28QMetalShaderResourceBindings24lastUsedGraphicsPipeline(
    QMetalShaderResourceBindings *self,
    QMetalGraphicsPipeline *value) {
  self->lastUsedGraphicsPipeline = value;
}

//  reads the data member QMetalComputePipeline *
//      QMetalShaderResourceBindings::lastUsedComputePipeline
extern "C" Q_DECL_EXPORT
QMetalComputePipeline *ritual_get_28QMetalShaderResourceBindings23lastUsedComputePipeline(
    QMetalShaderResourceBindings *self) {
  return self->lastUsedComputePipeline;
}

//  writes the data member QMetalComputePipeline *
//      QMetalShaderResourceBindings::lastUsedComputePipeline
extern "C" Q_DECL_EXPORT
void ritual_set_28QMetalShaderResourceBindings23lastUsedComputePipeline(
    QMetalShaderResourceBindings *self,
    QMetalComputePipeline *value) {
  self->lastUsedComputePipeline = value;
}

//  reads the data member uint QMetalShaderResourceBindings::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_28QMetalShaderResourceBindings10generation(
    QMetalShaderResourceBindings *self) {
  return self->generation;
}

//  writes the data member uint QMetalShaderResourceBindings::generation
extern "C" Q_DECL_EXPORT
void ritual_set_28QMetalShaderResourceBindings10generation(
    QMetalShaderResourceBindings *self,
    uint value) {
  self->generation = value;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal)

//  the QMetaType of QMetalShaderResourceBindings, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetalShaderResourceBindings() {
  return new QMetaType(QMetaType::fromType<QMetalShaderResourceBindings>());
}

#endif  // QT_CONFIG(metal)
