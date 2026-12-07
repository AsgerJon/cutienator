//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSSGRenderExtension that Python can take functions over in. Every QSSGRenderExtension
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSSGRenderExtensionCall0)(const void *, QSSGFrameData *, int *);
typedef void (*CuteQSSGRenderExtensionCall1)(const void *, QSSGFrameData *, int *);
typedef void (*CuteQSSGRenderExtensionCall2)(const void *, QSSGFrameData *, int *);
typedef void (*CuteQSSGRenderExtensionCall3)(const void *, int *);
typedef int (*CuteQSSGRenderExtensionCall4)(const void *, int *);
typedef int (*CuteQSSGRenderExtensionCall5)(const void *, int *);
class CuteQSSGRenderExtension : public QSSGRenderExtension {
public:
  using QSSGRenderExtension::QSSGRenderExtension;
  void *taken[6] = {};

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
    if (!std::strcmp(key, "_ZNK19QSSGRenderExtension4modeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QSSGRenderExtension5stageEv")) {
      taken[5] = call;
      return true;
    }
    return false;
  }

  //  bool QSSGRenderExtension::prepareData(QSSGFrameData &data)
  bool prepareData(QSSGFrameData &data) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSSGRenderExtensionCall0 call = reinterpret_cast<CuteQSSGRenderExtensionCall0>(taken[0]);
      bool given = call(this, &data, &handled);
      if (handled) return given;
    }
    return bool();
  }

  //  void QSSGRenderExtension::prepareRender(QSSGFrameData &data)
  void prepareRender(QSSGFrameData &data) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSSGRenderExtensionCall1 call = reinterpret_cast<CuteQSSGRenderExtensionCall1>(taken[1]);
      call(this, &data, &handled);
      if (handled) return;
    }
  }

  //  void QSSGRenderExtension::render(QSSGFrameData &data)
  void render(QSSGFrameData &data) override {
    if (taken[2]) {
      int handled = 0;
      CuteQSSGRenderExtensionCall2 call = reinterpret_cast<CuteQSSGRenderExtensionCall2>(taken[2]);
      call(this, &data, &handled);
      if (handled) return;
    }
  }

  //  void QSSGRenderExtension::resetForFrame()
  void resetForFrame() override {
    if (taken[3]) {
      int handled = 0;
      CuteQSSGRenderExtensionCall3 call = reinterpret_cast<CuteQSSGRenderExtensionCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  RenderMode QSSGRenderExtension::mode() const
  QSSGRenderExtension::RenderMode mode() const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSSGRenderExtensionCall4 call = reinterpret_cast<CuteQSSGRenderExtensionCall4>(taken[4]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSSGRenderExtension::RenderMode>(given);
    }
    return QSSGRenderExtension::RenderMode();
  }

  //  RenderStage QSSGRenderExtension::stage() const
  QSSGRenderExtension::RenderStage stage() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSSGRenderExtensionCall5 call = reinterpret_cast<CuteQSSGRenderExtensionCall5>(taken[5]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSSGRenderExtension::RenderStage>(given);
    }
    return QSSGRenderExtension::RenderStage();
  }
};

//  QSSGRenderExtension::~QSSGRenderExtension()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRenderExtensionD1Ev(QSSGRenderExtension *self) {
  delete self;
}

//  bool QSSGRenderExtension::prepareData(QSSGFrameData &data)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QSSGRenderExtension11prepareDataER13QSSGFrameData(
    QSSGRenderExtension *self,
    QSSGFrameData *data) {
  return self->prepareData(*data);
}

//  void QSSGRenderExtension::prepareRender(QSSGFrameData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRenderExtension13prepareRenderER13QSSGFrameData(
    QSSGRenderExtension *self,
    QSSGFrameData *data) {
  self->prepareRender(*data);
}

//  void QSSGRenderExtension::render(QSSGFrameData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRenderExtension6renderER13QSSGFrameData(
    QSSGRenderExtension *self,
    QSSGFrameData *data) {
  self->render(*data);
}

//  void QSSGRenderExtension::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRenderExtension13resetForFrameEv(
    QSSGRenderExtension *self) {
  self->resetForFrame();
}

//  RenderMode QSSGRenderExtension::mode() const
extern "C" Q_DECL_EXPORT
QSSGRenderExtension::RenderMode ritual_ZNK19QSSGRenderExtension4modeEv(
    const QSSGRenderExtension *self) {
  return self->mode();
}

//  RenderStage QSSGRenderExtension::stage() const
extern "C" Q_DECL_EXPORT
QSSGRenderExtension::RenderStage ritual_ZNK19QSSGRenderExtension5stageEv(
    const QSSGRenderExtension *self) {
  return self->stage();
}

//  a Python function taken by a CuteQSSGRenderExtension, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSSGRenderExtension(
    QSSGRenderExtension *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSSGRenderExtension *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QSSGRenderExtension *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderExtension *> *ritual_list_make_QSSGRenderExtension_ptr() {
  return new QList<QSSGRenderExtension *>();
}

//  void QList<QSSGRenderExtension *>::append(const QSSGRenderExtension *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderExtension_ptr(
    QList<QSSGRenderExtension *> *self,
    QSSGRenderExtension *element) {
  self->append(element);
}

//  qsizetype QList<QSSGRenderExtension *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderExtension_ptr(
    const QList<QSSGRenderExtension *> *self) {
  return self->size();
}

//  const QSSGRenderExtension * &QList<QSSGRenderExtension *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QSSGRenderExtension *ritual_list_at_QSSGRenderExtension_ptr(
    const QList<QSSGRenderExtension *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSSGRenderExtension *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderExtension_ptr(
    QList<QSSGRenderExtension *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGRenderExtension::QSSGRenderExtension()
extern "C" Q_DECL_EXPORT
QSSGRenderExtension *ritual_ZN19QSSGRenderExtensionC1Ev() {
  return new CuteQSSGRenderExtension();
}

//  QSSGRenderExtension::QSSGRenderExtension(Type inType, FlagT inFlags)
extern "C" Q_DECL_EXPORT
QSSGRenderExtension *ritual_ZN19QSSGRenderExtensionC1EN21QSSGRenderGraphObject4TypeEj(
    QSSGRenderGraphObject::Type inType,
    QSSGRenderGraphObject::FlagT inFlags) {
  return new CuteQSSGRenderExtension(inType, inFlags);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderExtension, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderExtension() {
  return new QMetaType(QMetaType::fromType<QSSGRenderExtension>());
}

//  the QMetaType of QList<QSSGRenderExtension *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderExtension_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderExtension *>>());
}

//  the QMetaSequence of QList<QSSGRenderExtension *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderExtension_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderExtension *>>());
}
