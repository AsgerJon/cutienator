//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgrendernode.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsgrendernode.h>
#include <QtCore/qrect.h>
#include <cstring>

//  A QSGRenderNode::RenderState that Python can take functions over in. Every QSGRenderNode::RenderState
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQSGRenderNode_RenderStateCall0)(const void *, int *);
typedef const QRect * (*CuteQSGRenderNode_RenderStateCall1)(const void *, int *);
typedef bool (*CuteQSGRenderNode_RenderStateCall2)(const void *, int *);
typedef int (*CuteQSGRenderNode_RenderStateCall3)(const void *, int *);
typedef bool (*CuteQSGRenderNode_RenderStateCall4)(const void *, int *);
typedef void * (*CuteQSGRenderNode_RenderStateCall5)(const void *, int *);
typedef void * (*CuteQSGRenderNode_RenderStateCall6)(const void *, const char *, int *);
class CuteQSGRenderNode_RenderState : public QSGRenderNode::RenderState {
public:
  using QSGRenderNode::RenderState::RenderState;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK13QSGRenderNode11RenderState16projectionMatrixEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QSGRenderNode11RenderState11scissorRectEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QSGRenderNode11RenderState14scissorEnabledEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QSGRenderNode11RenderState12stencilValueEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QSGRenderNode11RenderState14stencilEnabledEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QSGRenderNode11RenderState10clipRegionEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QSGRenderNode11RenderState3getEPKc")) {
      taken[6] = call;
      return true;
    }
    return false;
  }

  //  const QMatrix4x4 *QSGRenderNode::RenderState::projectionMatrix()
  //      const
  const QMatrix4x4 *projectionMatrix() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGRenderNode_RenderStateCall0 cuteCall = reinterpret_cast<CuteQSGRenderNode_RenderStateCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QMatrix4x4 *>(cuteGiven);
    }
    return nullptr;
  }

  //  QRect QSGRenderNode::RenderState::scissorRect() const
  QRect scissorRect() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGRenderNode_RenderStateCall1 cuteCall = reinterpret_cast<CuteQSGRenderNode_RenderStateCall1>(taken[1]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRect();
  }

  //  bool QSGRenderNode::RenderState::scissorEnabled() const
  bool scissorEnabled() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSGRenderNode_RenderStateCall2 cuteCall = reinterpret_cast<CuteQSGRenderNode_RenderStateCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  int QSGRenderNode::RenderState::stencilValue() const
  int stencilValue() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSGRenderNode_RenderStateCall3 cuteCall = reinterpret_cast<CuteQSGRenderNode_RenderStateCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  bool QSGRenderNode::RenderState::stencilEnabled() const
  bool stencilEnabled() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSGRenderNode_RenderStateCall4 cuteCall = reinterpret_cast<CuteQSGRenderNode_RenderStateCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  const QRegion *QSGRenderNode::RenderState::clipRegion() const
  const QRegion *clipRegion() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSGRenderNode_RenderStateCall5 cuteCall = reinterpret_cast<CuteQSGRenderNode_RenderStateCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QRegion *>(cuteGiven);
    }
    return nullptr;
  }

  //  void *QSGRenderNode::RenderState::get(const char *state) const
  void *get(const char *state) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSGRenderNode_RenderStateCall6 cuteCall = reinterpret_cast<CuteQSGRenderNode_RenderStateCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, state, &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QSGRenderNode::RenderState::get(state);
  }
};

//  QSGRenderNode::RenderState::~RenderState()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRenderNode11RenderStateD1Ev(
    QSGRenderNode::RenderState *self) {
  delete self;
}

//  const QMatrix4x4 *QSGRenderNode::RenderState::projectionMatrix() const
extern "C" Q_DECL_EXPORT
const QMatrix4x4 *ritual_ZNK13QSGRenderNode11RenderState16projectionMatrixEv(
    const QSGRenderNode::RenderState *self) {
  return self->projectionMatrix();
}

//  QRect QSGRenderNode::RenderState::scissorRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK13QSGRenderNode11RenderState11scissorRectEv(
    const QSGRenderNode::RenderState *self) {
  return new QRect(self->scissorRect());
}

//  bool QSGRenderNode::RenderState::scissorEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QSGRenderNode11RenderState14scissorEnabledEv(
    const QSGRenderNode::RenderState *self) {
  return self->scissorEnabled();
}

//  int QSGRenderNode::RenderState::stencilValue() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QSGRenderNode11RenderState12stencilValueEv(
    const QSGRenderNode::RenderState *self) {
  return self->stencilValue();
}

//  bool QSGRenderNode::RenderState::stencilEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QSGRenderNode11RenderState14stencilEnabledEv(
    const QSGRenderNode::RenderState *self) {
  return self->stencilEnabled();
}

//  const QRegion *QSGRenderNode::RenderState::clipRegion() const
extern "C" Q_DECL_EXPORT
const QRegion *ritual_ZNK13QSGRenderNode11RenderState10clipRegionEv(
    const QSGRenderNode::RenderState *self) {
  return self->clipRegion();
}

//  void *QSGRenderNode::RenderState::get(const char *state) const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK13QSGRenderNode11RenderState3getEPKc(
    const QSGRenderNode::RenderState *self,
    const char *state) {
  return self->get(state);
}

//  a Python function taken by a CuteQSGRenderNode_RenderState, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGRenderNode_RenderState(
    QSGRenderNode::RenderState *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGRenderNode_RenderState *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGRenderNode::RenderState::RenderState()
extern "C" Q_DECL_EXPORT
QSGRenderNode::RenderState *ritual_ZN13QSGRenderNode11RenderStateC1Ev() {
  return new CuteQSGRenderNode_RenderState();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  void *QSGRenderNode::RenderState::get(const char *state) const
extern "C" Q_DECL_EXPORT
void *ritual_own_ZNK13QSGRenderNode11RenderState3getEPKc(
    const QSGRenderNode::RenderState *self,
    const char *state) {
  return self->QSGRenderNode::RenderState::get(state);
}

//  the QMetaType of QSGRenderNode::RenderState, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGRenderNode_RenderState() {
  return new QMetaType(QMetaType::fromType<QSGRenderNode::RenderState>());
}
