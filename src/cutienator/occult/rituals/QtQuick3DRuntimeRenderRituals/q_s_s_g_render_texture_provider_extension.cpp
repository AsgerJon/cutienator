//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSSGRenderTextureProviderExtension that Python can take functions over in. Every QSSGRenderTextureProviderExtension
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSSGRenderTextureProviderExtensionCall0)(const void *, QSSGFrameData *, int *);
typedef void (*CuteQSSGRenderTextureProviderExtensionCall1)(const void *, QSSGFrameData *, int *);
typedef void (*CuteQSSGRenderTextureProviderExtensionCall2)(const void *, QSSGFrameData *, int *);
typedef void (*CuteQSSGRenderTextureProviderExtensionCall3)(const void *, int *);
class CuteQSSGRenderTextureProviderExtension : public QSSGRenderTextureProviderExtension {
public:
  using QSSGRenderTextureProviderExtension::QSSGRenderTextureProviderExtension;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QSSGRenderExtension11prepareDataER13QSSGFrameData")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QSSGRenderExtension13prepareRenderER13QSSGFrameData")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QSSGRenderExtension6renderER13QSSGFrameData")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QSSGRenderExtension13resetForFrameEv")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  bool QSSGRenderExtension::prepareData(QSSGFrameData &data)
  bool prepareData(QSSGFrameData &data) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSSGRenderTextureProviderExtensionCall0 call = reinterpret_cast<CuteQSSGRenderTextureProviderExtensionCall0>(taken[0]);
      bool given = call(this, &data, &handled);
      if (handled) return given;
    }
    return bool();
  }

  //  void QSSGRenderExtension::prepareRender(QSSGFrameData &data)
  void prepareRender(QSSGFrameData &data) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSSGRenderTextureProviderExtensionCall1 call = reinterpret_cast<CuteQSSGRenderTextureProviderExtensionCall1>(taken[1]);
      call(this, &data, &handled);
      if (handled) return;
    }
  }

  //  void QSSGRenderExtension::render(QSSGFrameData &data)
  void render(QSSGFrameData &data) override {
    if (taken[2]) {
      int handled = 0;
      CuteQSSGRenderTextureProviderExtensionCall2 call = reinterpret_cast<CuteQSSGRenderTextureProviderExtensionCall2>(taken[2]);
      call(this, &data, &handled);
      if (handled) return;
    }
  }

  //  void QSSGRenderExtension::resetForFrame()
  void resetForFrame() override {
    if (taken[3]) {
      int handled = 0;
      CuteQSSGRenderTextureProviderExtensionCall3 call = reinterpret_cast<CuteQSSGRenderTextureProviderExtensionCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
  }
};

//  QSSGRenderTextureProviderExtension::~QSSGRenderTextureProviderExtension()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QSSGRenderTextureProviderExtensionD1Ev(
    QSSGRenderTextureProviderExtension *self) {
  delete self;
}

//  RenderMode QSSGRenderTextureProviderExtension::mode() const
extern "C" Q_DECL_EXPORT
QSSGRenderExtension::RenderMode ritual_ZNK34QSSGRenderTextureProviderExtension4modeEv(
    const QSSGRenderTextureProviderExtension *self) {
  return self->mode();
}

//  RenderStage QSSGRenderTextureProviderExtension::stage() const
extern "C" Q_DECL_EXPORT
QSSGRenderExtension::RenderStage ritual_ZNK34QSSGRenderTextureProviderExtension5stageEv(
    const QSSGRenderTextureProviderExtension *self) {
  return self->stage();
}

//  a Python function taken by a CuteQSSGRenderTextureProviderExtension, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSSGRenderTextureProviderExtension(
    QSSGRenderTextureProviderExtension *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSSGRenderTextureProviderExtension *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGRenderTextureProviderExtension::QSSGRenderTextureProviderExtension()
extern "C" Q_DECL_EXPORT
QSSGRenderTextureProviderExtension *ritual_ZN34QSSGRenderTextureProviderExtensionC1Ev() {
  return new CuteQSSGRenderTextureProviderExtension();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderTextureProviderExtension, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderTextureProviderExtension() {
  return new QMetaType(QMetaType::fromType<QSSGRenderTextureProviderExtension>());
}
