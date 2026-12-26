//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgrendernode.h, Qt 6.12.0. Edited by hand on 2026-12-14:
//  ritual_cute_sg_render_node_render_target and
//  ritual_cute_sg_render_node_command_buffer added, for
//  QSGRenderNode.renderTarget and commandBuffer, which give a
//  QRhiRenderTarget and a QRhiCommandBuffer, eldritch classes. Kept as it is
//  when RitualGenerator writes the file again. Edited by hand on 2026-12-22
//  (the ledger's P215): the Cute++ class tells Python of its end.
//  Edited by hand on 2026-12-26 (the ledger's P360): a key of 'take'.
#include <QtQuick/QtQuick>
#include <QtQuick/qsgrendernode.h>
#include <QtQuick/private/qsgrendernode_p.h>
#include <QtCore/qrect.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  Tells Python that an object of the scene graph goes; written by hand in
//  cute_scene_ends.cpp.
void cuteSceneEnd(const void *object);

//  A QSGRenderNode that Python can take functions over in. Every QSGRenderNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSGRenderNodeCall0)(const void *, int *);
typedef void (*CuteQSGRenderNodeCall1)(const void *, int *);
typedef void (*CuteQSGRenderNodeCall2)(const void *, const QSGRenderNode::RenderState *, int *);
typedef void (*CuteQSGRenderNodeCall3)(const void *, int *);
typedef int (*CuteQSGRenderNodeCall4)(const void *, int *);
typedef const QRectF * (*CuteQSGRenderNodeCall5)(const void *, int *);
typedef bool (*CuteQSGRenderNodeCall6)(const void *, int *);
typedef void (*CuteQSGRenderNodeCall7)(const void *, int *);
class CuteQSGRenderNode : public QSGRenderNode {
public:
  using QSGRenderNode::QSGRenderNode;
  void *taken[8] = {};
  ~CuteQSGRenderNode() override { cuteSceneEnd(this); }

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK13QSGRenderNode13changedStatesEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QSGRenderNode7prepareEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QSGRenderNode6renderEPKNS_11RenderStateE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QSGRenderNode16releaseResourcesEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QSGRenderNode5flagsEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QSGRenderNode4rectEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QSGNode16isSubtreeBlockedEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QSGNode10preprocessEv")) {
      taken[7] = call;
      return true;
    }
    return false;
  }

  //  StateFlags QSGRenderNode::changedStates() const
  QSGRenderNode::StateFlags changedStates() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGRenderNodeCall0 cuteCall = reinterpret_cast<CuteQSGRenderNodeCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QSGRenderNode::StateFlag>::fromInt(cuteGiven);
    }
    return QSGRenderNode::changedStates();
  }

  //  void QSGRenderNode::prepare()
  void prepare() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGRenderNodeCall1 cuteCall = reinterpret_cast<CuteQSGRenderNodeCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRenderNode::prepare();
  }

  //  void QSGRenderNode::render(const RenderState *state)
  void render(const QSGRenderNode::RenderState *state) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSGRenderNodeCall2 cuteCall = reinterpret_cast<CuteQSGRenderNodeCall2>(taken[2]);
      cuteCall(this, state, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QSGRenderNode::releaseResources()
  void releaseResources() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSGRenderNodeCall3 cuteCall = reinterpret_cast<CuteQSGRenderNodeCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRenderNode::releaseResources();
  }

  //  RenderingFlags QSGRenderNode::flags() const
  QSGRenderNode::RenderingFlags flags() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSGRenderNodeCall4 cuteCall = reinterpret_cast<CuteQSGRenderNodeCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QSGRenderNode::RenderingFlag>::fromInt(cuteGiven);
    }
    return QSGRenderNode::flags();
  }

  //  QRectF QSGRenderNode::rect() const
  QRectF rect() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSGRenderNodeCall5 cuteCall = reinterpret_cast<CuteQSGRenderNodeCall5>(taken[5]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSGRenderNode::rect();
  }

  //  bool QSGNode::isSubtreeBlocked() const
  bool isSubtreeBlocked() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSGRenderNodeCall6 cuteCall = reinterpret_cast<CuteQSGRenderNodeCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGNode::isSubtreeBlocked();
  }

  //  void QSGNode::preprocess()
  void preprocess() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSGRenderNodeCall7 cuteCall = reinterpret_cast<CuteQSGRenderNodeCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGNode::preprocess();
  }
};

//  QSGRenderNode::QSGRenderNode()
extern "C" Q_DECL_EXPORT
QSGRenderNode *ritual_ZN13QSGRenderNodeC1Ev() {
  return new CuteQSGRenderNode();
}

//  QSGRenderNode::~QSGRenderNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRenderNodeD1Ev(QSGRenderNode *self) {
  delete self;
}

//  StateFlags QSGRenderNode::changedStates() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QSGRenderNode13changedStatesEv(const QSGRenderNode *self) {
  return static_cast<int>(self->changedStates().toInt());
}

//  void QSGRenderNode::prepare()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRenderNode7prepareEv(QSGRenderNode *self) {
  self->prepare();
}

//  void QSGRenderNode::render(const RenderState *state)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRenderNode6renderEPKNS_11RenderStateE(
    QSGRenderNode *self,
    const QSGRenderNode::RenderState *state) {
  self->render(state);
}

//  void QSGRenderNode::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRenderNode16releaseResourcesEv(QSGRenderNode *self) {
  self->releaseResources();
}

//  RenderingFlags QSGRenderNode::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QSGRenderNode5flagsEv(const QSGRenderNode *self) {
  return static_cast<int>(self->flags().toInt());
}

//  QRectF QSGRenderNode::rect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QSGRenderNode4rectEv(const QSGRenderNode *self) {
  return new QRectF(self->rect());
}

//  const QMatrix4x4 *QSGRenderNode::projectionMatrix() const
extern "C" Q_DECL_EXPORT
const QMatrix4x4 *ritual_ZNK13QSGRenderNode16projectionMatrixEv(
    const QSGRenderNode *self) {
  return self->projectionMatrix();
}

//  const QMatrix4x4 *QSGRenderNode::projectionMatrix(qsizetype index) const
extern "C" Q_DECL_EXPORT
const QMatrix4x4 *ritual_ZNK13QSGRenderNode16projectionMatrixEx(
    const QSGRenderNode *self,
    qsizetype index) {
  return self->projectionMatrix(index);
}

//  const QMatrix4x4 *QSGRenderNode::matrix() const
extern "C" Q_DECL_EXPORT
const QMatrix4x4 *ritual_ZNK13QSGRenderNode6matrixEv(
    const QSGRenderNode *self) {
  return self->matrix();
}

//  const QSGClipNode *QSGRenderNode::clipList() const
extern "C" Q_DECL_EXPORT
const QSGClipNode *ritual_ZNK13QSGRenderNode8clipListEv(
    const QSGRenderNode *self) {
  return self->clipList();
}

//  qreal QSGRenderNode::inheritedOpacity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QSGRenderNode16inheritedOpacityEv(
    const QSGRenderNode *self) {
  return self->inheritedOpacity();
}

//  a Python function taken by a CuteQSGRenderNode, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGRenderNode(
    QSGRenderNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGRenderNode *>(self)->take(key, call);
}

//  the QMetaType of QSGRenderNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGRenderNode() {
  return new QMetaType(QMetaType::fromType<QSGRenderNode>());
}

//  StateFlags QSGRenderNode::changedStates() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK13QSGRenderNode13changedStatesEv(
    const QSGRenderNode *self) {
  return static_cast<int>(self->QSGRenderNode::changedStates().toInt());
}

//  void QSGRenderNode::prepare()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QSGRenderNode7prepareEv(QSGRenderNode *self) {
  self->QSGRenderNode::prepare();
}

//  void QSGRenderNode::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QSGRenderNode16releaseResourcesEv(QSGRenderNode *self) {
  self->QSGRenderNode::releaseResources();
}

//  RenderingFlags QSGRenderNode::flags() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK13QSGRenderNode5flagsEv(const QSGRenderNode *self) {
  return static_cast<int>(self->QSGRenderNode::flags().toInt());
}

//  QRectF QSGRenderNode::rect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK13QSGRenderNode4rectEv(const QSGRenderNode *self) {
  return new QRectF(self->QSGRenderNode::rect());
}

//  QRhiRenderTarget *QSGRenderNode::renderTarget() const
//  Added by hand on 2026-12-14: QRhiRenderTarget is an eldritch class,
//  which Qt hands out here.
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_cute_sg_render_node_render_target(
    const QSGRenderNode *self) {
  return self->renderTarget();
}

//  QRhiCommandBuffer *QSGRenderNode::commandBuffer() const
//  Added by hand on 2026-12-14: QRhiCommandBuffer is an eldritch class,
//  which Qt hands out here.
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer *ritual_cute_sg_render_node_command_buffer(
    const QSGRenderNode *self) {
  return self->commandBuffer();
}

//  How many projection matrices the node has now, which Qt keeps to itself:
//  'QSGRenderNode::projectionMatrix(qsizetype index)' reads one without a
//  look. Added by hand on 2026-12-22 (the ledger's P215).
extern "C" Q_DECL_EXPORT
long long ritual_cute_sg_render_node_matrix_count(QSGRenderNode *self) {
  return QSGRenderNodePrivate::get(self)->m_projectionMatrix.size();
}
